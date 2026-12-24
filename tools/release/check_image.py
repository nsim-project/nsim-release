#!/usr/bin/env python3
"""核对多架构发布镜像（OCI 归档）：该有的平台都在、/app/nsim 就是发布的那个文件、许可文件都在、层里没有源码。

由 docker-release.sh 调用，不单独用。为什么要它：镜像推出去之后就收不回来了，
而「镜像里有没有源码 / .git / 别的二进制」在 docker build 的输出里根本看不出来。

做五件事，任何一件不过就非零退出：

1. index 里的平台与预期一一对应（少一个说明那个平台没构建出来，多一个说明混进了别的东西，
   例如 provenance 证明 —— 那是 unknown/unknown 平台，带构建环境信息，脚本已用 --provenance=false 关掉）。
2. 每个平台的 /app/nsim 与 dist/release/<版本>/ 里对应架构的文件逐字节一致（比 sha256）。
3. 每个平台的 /app/ 下有 LICENSE、EULA.md、THIRD_PARTY_NOTICES.txt，且与发布目录里的同名文件逐字节一致（2026-11-24）：
   LICENSE 指向 EULA.md（二进制许可条款）；THIRD_PARTY_NOTICES.txt 汇总第三方开源组件的版权与许可全文，镜像里缺它就不满足再分发合规要求（许可审计 A 第 2 项）。
4. 所有层里不许有源码形态的路径（*.go、go.mod、vendor/、.git、web/src …）。
   顺带把每个平台除 /app/nsim 外的全部普通文件与镜像配置解到 --extract-dir，交给 binscan 扫禁用字符串
   （/app/nsim 已在 make release 里扫过，这里只比哈希）。

5. 按最终合并状态核对容器许可全文摘要、书面承诺和每个 apk 包的完整版本。

用法：
    check_image.py --oci X.tar --release-dir dist/release/v1.0.0 --version v1.0.0 \
        --arch-platforms "amd64=linux/amd64 armv7=linux/arm/v7" --extract-dir /tmp/x
解出来的文件清单按平台写在 --extract-dir/<平台用 _ 连起来>.files，每行一个路径。
"""

import argparse
import hashlib
import io
import json
import os
from pathlib import PurePosixPath
import re
import sys
import tarfile

# 源码形态的路径。镜像里只该有 alpine、运行库、PC/SC 运行时与 nsim 本身。
FORBIDDEN_PATH = re.compile(
    r"(\.go$|(^|/)go\.(mod|sum|work)$|(^|/)vendor/|(^|/)\.git(/|$)|(^|/)web/src/|(^|/)node_modules/"
    r"|(^|/)internal/(server|domain|transport|platform)/|(^|/)cmd/nsim/|(^|/)api/openapi/)"
)


# 镜像 /app/ 下必须有、且与发布目录同名文件逐字节一致的许可文件（Dockerfile.release、docker-release.sh 放进去）。
LEGAL_FILES = ("LICENSE", "EULA.md", "THIRD_PARTY_NOTICES.txt")

CONTAINER_LEGAL_FILES = ("GPL-2.0.txt", "LGPL-2.1.txt", "CONTAINER_SOURCE_OFFER.txt")
LICENSE_HASHES = {
    "GPL-2.0.txt": "edaef632cbb643e4e7a221717a6c441a4c1a7c918e6e4d56debc3d8739b233f6",
    "LGPL-2.1.txt": "9f3f04d139eb08ddc28cbf7276a2963ba44141016a077ce5f3748fee5b61d02f",
}
APK_DB = "lib/apk/db/installed"
OFFER = "app/CONTAINER_SOURCE_OFFER.txt"
OFFER_HEADER = "P\tV\tA\tL\to\tc"
OFFER_TERMS = (
    "GPLv2 §3(b)", "LGPLv2.1 §4", "LGPLv2.1 §6(b)", "LGPLv2.1 §6(c)",
    "Written Offer", "at least three (3) years", "any third party",
    "complete machine-readable copy of the corresponding source code",
    "distribution patches", "APKBUILD", "build and installation scripts",
    "cost of physically performing source distribution", "https://github.com/nsim-project/nsim-release/issues",
    "/app/GPL-2.0.txt", "/app/LGPL-2.1.txt", "/opt/nsim/pcsc/VERSIONS",
    "/opt/nsim/pcsc/sources/", "/opt/nsim/pcsc/licenses/SOURCE_OFFER.txt",
)


def installed_packages(data):
    # 字段的值仍可包含冒号。独立解析最终数据库，避免照抄构建脚本的漏包错误。
    record = {}
    for line in data.decode().splitlines() + [""]:
        if line:
            if line.startswith(("P:", "V:")):
                if line[0] in record:
                    raise ValueError("apk 软件包字段重复")
                record[line[0]] = line[2:]
        elif record:
            if not record.get("P") or not record.get("V"):
                raise ValueError("apk 软件包缺少名称或版本")
            yield record["P"], record["V"]
            record = {}


def check_container_legal(tree, payloads):
    for name in CONTAINER_LEGAL_FILES:
        digest = tree.get("app/" + name)
        if digest in (None, "special", "dir", hashlib.sha256(b"").hexdigest()):
            raise ValueError(f"/app/{name} 缺失或不是非空普通文件")
        if name in LICENSE_HASHES and digest != LICENSE_HASHES[name]:
            raise ValueError(f"/app/{name} 许可摘要错误")

    # 只由合并树的最终摘要定位正文，旧层中已被覆盖或删除的文件不能充当证据。
    text = payloads[tree[OFFER]].decode()
    preamble, sep, table = text.partition("\n" + OFFER_HEADER + "\n")
    normalized = " ".join(preamble.split())
    for term in OFFER_TERMS:
        if term not in normalized:
            raise ValueError(f"源码声明缺少 {term}")
    if not sep or not table.strip():
        raise ValueError("缺少 apk 清单")
    offered = set()
    for row in table.splitlines():
        cols = row.split("\t")
        if len(cols) != 6 or not all(cols[:3]):
            raise ValueError("apk 清单记录格式错误")
        offered.add(tuple(cols[:2]))
    if APK_DB in tree:
        if tree[APK_DB] not in payloads:
            raise ValueError("apk 数据库不是普通文件")
        installed = set(installed_packages(payloads[tree[APK_DB]]))
        if not installed or installed != offered:
            raise ValueError(f"源码声明与 apk 包名和版本不一致 {sorted(installed ^ offered)}")


def platform_key(p):
    s = p["os"] + "/" + p["architecture"]
    if p.get("variant"):
        s += "/" + p["variant"]
    return s


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize(name):
    # 只折叠路径分隔符和 "." 分量，不能吃掉 .git 的前导点。
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts or "\\" in name or any(ord(c) < 32 for c in name):
        raise ValueError(f"危险归档路径 {name!r}")
    return str(path)


def blob(oci, descriptor):
    digest = descriptor["digest"]
    if not re.fullmatch(r"sha256:[a-f0-9]{64}", digest):
        raise ValueError("非法描述符摘要")
    path = "blobs/" + digest.replace(":", "/")
    member = oci.getmember(path)
    if not member.isfile() or type(descriptor["size"]) is not int or member.size != descriptor["size"]:
        raise ValueError(f"描述符大小不符 {path}")
    data = oci.extractfile(member).read()
    if hashlib.sha256(data).hexdigest() != digest[7:]:
        raise ValueError(f"描述符摘要不符 {path}")
    return data


def merge_layer(tree, layer, out, files, payloads):
    # whiteout 只影响先前的层，无论标记在当前层中的排列顺序。
    updates = {}
    removed = set()
    opaque = set()
    for member in layer:
        name = normalize(member.name)
        path = PurePosixPath(name)
        if FORBIDDEN_PATH.search(name) or FORBIDDEN_PATH.search(name + "/"):
            raise ValueError(f"层内出现源码路径 {name}")
        if path.name.startswith(".wh."):
            if not member.isfile() or member.size:
                raise ValueError("非法 whiteout")
            if path.name == ".wh..wh..opq":
                opaque.add(path.parent)
            elif path.name[4:] in ("", ".", ".."):
                raise ValueError("非法 whiteout 目标")
            else:
                removed.add(path.with_name(path.name[4:]))
            continue
        if name in updates:
            raise ValueError(f"层内重复路径 {name}")
        if member.isdir():
            updates[name] = "dir"
        elif member.isfile():
            data = layer.extractfile(member).read()
            updates[name] = hashlib.sha256(data).hexdigest()
            if name in (OFFER, APK_DB):
                payloads[updates[name]] = data
            if out and name != "app/nsim":
                # 使用顺序编号，归档内的路径不会影响宿主文件名或 xargs 参数。
                dest = os.path.join(out, f"file-{len(files)}")
                with open(dest, "xb") as f:
                    f.write(data)
                files.append(dest)
        else:
            updates[name] = "special"
    for name in list(tree):
        path = PurePosixPath(name)
        if path in removed or any(p in removed or p in opaque for p in path.parents):
            del tree[name]
    for name, kind in updates.items():
        if kind != "dir" and tree.get(name) == "dir":
            for child in list(tree):
                if child.startswith(name + "/"):
                    del tree[child]
        tree[name] = kind
    # 隐式父目录也必须是目录，链接不能替代 /app。
    for name in list(tree):
        for parent in PurePosixPath(name).parents:
            if tree.setdefault(str(parent), "dir") != "dir":
                raise ValueError(f"父路径不是目录 {parent}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--oci", required=True)
    ap.add_argument("--release-dir", required=True)
    ap.add_argument("--version", required=True)
    ap.add_argument("--arch-platforms", required=True)
    ap.add_argument("--extract-dir", default="")
    args = ap.parse_args()

    expected = {}
    for pair in args.arch_platforms.split():
        arch, plat = pair.split("=", 1)
        # docker 把 arm64 记成 linux/arm64（索引里也可能带 v8 变体），两种都认。
        if plat in expected or not re.fullmatch(r"linux/[a-z0-9]+(?:/v[0-9]+)?", plat) or not re.fullmatch("[a-z0-9]+", arch):
            raise ValueError("重复或非法平台")
        expected[plat] = arch
    if not expected:
        raise ValueError("未指定平台")

    errors = []
    with tarfile.open(args.oci) as oci:
        names = set()
        for member in oci.getmembers():
            name = normalize(member.name)
            if name in names or not (member.isfile() or member.isdir()):
                raise ValueError(f"重复或特殊 OCI 条目 {name}")
            names.add(name)
        index = json.loads(oci.extractfile("index.json").read())
        # buildx 的 oci 导出：index.json 指向一个镜像索引，索引里是各平台的清单。
        manifests = []
        aliases = {}
        for m in index["manifests"]:
            # 各引用仍要单独验大小、摘要。只折叠顶层同一索引的不同名称，
            # 不折叠索引内部的平台条目或来自不同索引的冲突。
            doc = json.loads(blob(oci, m))
            if "manifests" not in doc:
                manifests.append(m)
                continue
            ref = m.get("annotations", {}).get("org.opencontainers.image.ref.name")
            names = aliases.setdefault(m["digest"], set())
            if names:
                if not ref or None in names or ref in names:
                    raise ValueError("重复的 OCI 索引引用")
                names.add(ref)
                continue
            names.add(ref or None)
            manifests.extend(doc["manifests"])

        seen = {}
        for m in manifests:
            plat = platform_key(m.get("platform", {"os": "unknown", "architecture": "unknown"}))
            norm = "linux/arm64" if plat == "linux/arm64/v8" else plat
            if norm not in expected:
                errors.append(f"索引里多出平台 {plat}（预期只有 {sorted(expected)}）")
                continue
            if norm in seen:
                raise ValueError(f"重复平台 {plat}")
            seen[norm] = m

        for plat in expected:
            if plat not in seen:
                errors.append(f"索引里缺平台 {plat}")

        for plat, m in sorted(seen.items()):
            arch = expected[plat]
            manifest = json.loads(blob(oci, m))
            out_dir = ""
            files = []
            config_blob = blob(oci, manifest["config"])
            if args.extract_dir:
                out_dir = os.path.join(args.extract_dir, plat.replace("/", "_"))
                os.makedirs(out_dir, exist_ok=True)
                config_path = os.path.join(out_dir, "_image-config.json")
                with open(config_path, "wb") as f:
                    f.write(config_blob)
                files.append(config_path)

            tree = {}
            payloads = {}
            for layer in manifest["layers"]:
                raw = blob(oci, layer)
                with tarfile.open(fileobj=io.BytesIO(raw), mode="r:*") as lt:
                    merge_layer(tree, lt, out_dir, files, payloads)
            try:
                check_container_legal(tree, payloads)
            except ValueError as exc:
                errors.append(f"{plat} {exc}")
            nsim_digest = tree.get("app/nsim")
            legal_digests = {name: tree.get("app/" + name) for name in LEGAL_FILES}
            want_path = os.path.join(args.release_dir, f"nsim_{args.version}_linux_{arch}")
            want = sha256_file(want_path)
            if nsim_digest is None:
                errors.append(f"{plat} 镜像里没有 /app/nsim")
            elif nsim_digest != want:
                errors.append(f"{plat} 的 /app/nsim（{nsim_digest[:12]}）与发布文件 {os.path.basename(want_path)}（{want[:12]}）不一致")
            else:
                print(f"{plat}: /app/nsim 与 {os.path.basename(want_path)} 一致（sha256 {want[:16]}…），层数 {len(manifest['layers'])}")

            for legal in LEGAL_FILES:
                want_legal = sha256_file(os.path.join(args.release_dir, legal))
                got_legal = legal_digests.get(legal)
                if got_legal is None:
                    errors.append(f"{plat} 镜像里没有 /app/{legal}")
                elif got_legal != want_legal:
                    errors.append(f"{plat} 的 /app/{legal}（{got_legal[:12]}）与发布目录里的（{want_legal[:12]}）不一致")
            if all(legal_digests.get(x) == sha256_file(os.path.join(args.release_dir, x)) for x in LEGAL_FILES):
                print(f"{plat}: /app/ 下 {'、'.join(LEGAL_FILES)} 与发布目录一致")

            if args.extract_dir:
                with open(os.path.join(args.extract_dir, plat.replace("/", "_") + ".files"), "w") as f:
                    f.write("\n".join(files) + "\n")

    for e in errors:
        print("错误: " + e, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, TypeError, KeyError, OSError, tarfile.TarError) as exc:
        sys.exit(f"镜像核验失败 {exc}")
