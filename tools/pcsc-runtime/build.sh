#!/bin/sh
set -eu

# 在隔离的 Alpine 构建阶段运行，主程序仍以 CGO_ENABLED=0 构建。
runtime_output=${1:?需要运行时输出目录}
runtime_scripts=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
runtime_build=$(mktemp -d /tmp/nsim-pcsc-build.XXXXXX)
trap 'rm -rf "$runtime_build"' EXIT
mkdir -p "$runtime_output/bin" "$runtime_output/lib" "$runtime_output/drivers" "$runtime_output/licenses"

fetch_source() {
    source_name=$1
    source_commit=$2
    source_sha=$3
    curl -fsSL --retry 3 "https://codeload.github.com/LudovicRousseau/$source_name/tar.gz/$source_commit" -o "$runtime_build/$source_name.tar.gz"
    printf '%s  %s\n' "$source_sha" "$runtime_build/$source_name.tar.gz" | sha256sum -c -
    mkdir "$runtime_build/$source_name"
    tar -xzf "$runtime_build/$source_name.tar.gz" --strip-components=1 -C "$runtime_build/$source_name"
}

fetch_source PCSC ef322f6dd1483e4596fc8fc994a06ade55e7fb8b bb77c38c0ce6d3651b64c246f8d05d6cc4018212504cd2eeccd5da1506876f5d
fetch_source CCID c37cf6cb42279ce9648ff7314180c866d68f9e0d 7262e3a36d9c559f1cae09e47f804fca96659d7d665ff6378661033fcc0368da

export CFLAGS="-Os -ffile-prefix-map=$runtime_build=."
meson setup "$runtime_build/pcsc-build" "$runtime_build/PCSC" --prefix=/usr --libdir=lib --buildtype=minsize \
    -Dipcdir=/run/nsim-pcscd -Dlibsystemd=false -Dlibudev=false -Dlibusb=true -Dpolkit=false -Dserial=false
meson compile -C "$runtime_build/pcsc-build"
meson install -C "$runtime_build/pcsc-build"

# class 驱动同时匹配合规的新 CCID 型号，不把兼容范围固定在设备 ID 表里。
meson setup "$runtime_build/ccid-build" "$runtime_build/CCID" --prefix=/usr --libdir=lib --buildtype=minsize \
    -Dclass=true -Dudev-rules=false -Dserial=false
meson compile -C "$runtime_build/ccid-build"
meson install -C "$runtime_build/ccid-build"

cp /usr/sbin/pcscd "$runtime_output/bin/pcscd"
cp -L /usr/lib/libusb-1.0.so.0 "$runtime_output/lib/libusb-1.0.so.0"
for runtime_loader in /lib/ld-musl-*.so.1; do cp -L "$runtime_loader" "$runtime_output/lib/$(basename "$runtime_loader")"; done
cp -R /usr/lib/pcsc/drivers/ifd-ccid.bundle "$runtime_output/drivers/"
cp "$runtime_scripts/run" "$runtime_output/run"
chmod 0755 "$runtime_output/run"
cc -static -Os -s "$runtime_scripts/guard.c" -o "$runtime_output/bin/guard"
strip "$runtime_output/bin/pcscd" "$runtime_output/drivers/ifd-ccid.bundle/Contents/Linux/libccid.so"

cp "$runtime_build/PCSC/COPYING" "$runtime_output/licenses/pcsc-lite.txt"
cp "$runtime_build/CCID/COPYING" "$runtime_output/licenses/ccid.txt"
cp "$runtime_build/CCID/src/openct/LICENSE" "$runtime_output/licenses/openct.txt"
cp "$runtime_build/CCID/src/towitoko/COPYING" "$runtime_output/licenses/towitoko.txt"
cp "$runtime_scripts/licenses/musl.txt" "$runtime_output/licenses/musl.txt"
cp "$runtime_scripts/licenses/libusb.txt" "$runtime_output/licenses/libusb.txt"
cat > "$runtime_output/VERSIONS" <<'EOF'
pcsc-lite 2.5.5
https://github.com/LudovicRousseau/PCSC/tree/ef322f6dd1483e4596fc8fc994a06ade55e7fb8b
libccid 1.8.4
https://github.com/LudovicRousseau/CCID/tree/c37cf6cb42279ce9648ff7314180c866d68f9e0d
EOF
# 归档保留确切源码，便于审计和重新构建随包携带的开源驱动。
mkdir -p "$runtime_output/sources"
cp "$runtime_build/PCSC.tar.gz" "$runtime_output/sources/pcsc-lite.tar.gz"
cp "$runtime_build/CCID.tar.gz" "$runtime_output/sources/ccid.tar.gz"
cp "$runtime_scripts/guard.c" "$runtime_output/sources/guard.c"
# libusb 来自独立构建层，最终镜像的 apk 数据库无法还原它的版本和发行版补丁。
builder_release=$(cat /etc/alpine-release)
builder_image='alpine:3.24.3@sha256:be2656061b536c1883c4034790e21d0a09c5aaaf51968b89368a3c0371ea2c9a'
libusb_info=$(awk '
/^P:/ { pkg=substr($0,3); ver=arch=origin=commit="" }
/^V:/ { ver=substr($0,3) }
/^A:/ { arch=substr($0,3) }
/^o:/ { origin=substr($0,3) }
/^c:/ { commit=substr($0,3) }
function save() {
    if (pkg == "libusb" && ver != "" && arch != "") {
        print "libusb-" ver, arch, "origin=" origin, "aports=" commit
        found=1
    }
    pkg=""
}
/^$/ { save() }
END { save(); if (!found) exit 1 }
' /lib/apk/db/installed)
printf 'Builder: %s (Alpine %s)\n%s\n' "$builder_image" "$builder_release" "$libusb_info" >> "$runtime_output/VERSIONS"
apk info -e -v musl >> "$runtime_output/VERSIONS"
libusb_pkg="${libusb_info%% *}"
libusb_ver="${libusb_pkg#libusb-}"
libusb_ver="${libusb_ver%-r*}"
cat > "$runtime_output/licenses/SOURCE_OFFER.txt" <<EOF
nSIM Bundled PC/SC Runtime — Open Source Corresponding Source & Written Offer
=============================================================================

This runtime directory includes the following copyleft / open-source components:

1. pcsc-lite 2.5.5 (BSD-3-Clause)
   Corresponding source archived in: sources/pcsc-lite.tar.gz
   Upstream: https://github.com/LudovicRousseau/PCSC/tree/ef322f6dd1483e4596fc8fc994a06ade55e7fb8b

2. libccid 1.8.4 (LGPLv2.1+)
   Corresponding source archived in: sources/ccid.tar.gz
   Upstream: https://github.com/LudovicRousseau/CCID/tree/c37cf6cb42279ce9648ff7314180c866d68f9e0d

3. libusb (${libusb_pkg}, LGPLv2.1+)
   Bundled unmodified as shared library: lib/libusb-1.0.so.0 (replaceable per LGPLv2.1 §6(b))
   Builder: ${builder_image} (Alpine ${builder_release})
   Package: ${libusb_info}
   Upstream corresponding source: https://github.com/libusb/libusb/releases/tag/v${libusb_ver}
   Alpine Linux 3.24 package recipe: https://gitlab.alpinelinux.org/alpine/aports/-/tree/3.24-stable/main/libusb

LGPLv2.1 §4 covers library distribution and corresponding source.
Written Offer for Corresponding Source (LGPLv2.1 §6(c)):
For a period of at least three (3) years from the date of distribution of this
runtime, nSIM will provide any third party a complete machine-readable copy of the corresponding
source code for libusb (${libusb_pkg}) and libccid (1.8.4), including distribution
patches, APKBUILD, build scripts and applicable LGPLv2.1 §6(a) materials,
upon request via https://github.com/nsim-project/nsim-release/issues at no more than the
cost of physically performing source distribution.
EOF
