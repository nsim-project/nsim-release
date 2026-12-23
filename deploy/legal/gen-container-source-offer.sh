#!/bin/sh
set -eu

# 第二个参数仅供离线测试指定根目录，镜像构建始终从最终运行层读取。
BASE_IMAGE=${1:-${BASE_IMAGE:-}}
root=${2:-}
db=$root/lib/apk/db/installed
[ -s "$db" ] || { echo "缺少已安装软件包数据库 $db" >&2; exit 1; }
release=$(cat "$root/etc/alpine-release")
[ -n "$release" ] || exit 1
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT

# 不用管道，避免排序成功掩盖读取、解析或写入失败。最后一包可能没有空行。
awk '
function flush() {
    if (record) {
        if (p == "" || v == "" || a == "") { bad = 1; exit 1 }
        printf "%s\t%s\t%s\t%s\t%s\t%s\n", p, v, a, l, o, c
    }
    p = v = a = l = o = c = ""
    record = 0
}
/^$/ { flush(); next }
{ record = 1 }
/^P:/ { p = substr($0, 3) }
/^V:/ { v = substr($0, 3) }
/^A:/ { a = substr($0, 3) }
/^L:/ { l = substr($0, 3) }
/^o:/ { o = substr($0, 3) }
/^c:/ { c = substr($0, 3) }
END { if (!bad) flush() }
' "$db" > "$tmp"
[ -s "$tmp" ] || { echo "已安装软件包清单为空" >&2; exit 1; }

cat <<EOF_OFFER
nSIM Container Image - Corresponding Source and Written Offer
Alpine release: $release
Base image: ${BASE_IMAGE:-unspecified}

GPLv2 §3(b) and LGPLv2.1 §6(c) - Written Offer
For at least three (3) years from the date of distribution of this image,
nSIM will provide any third party, on request, a complete machine-readable
copy of the corresponding source code for the GPL and LGPL components in
this image, including distribution patches, APKBUILD files, build and
installation scripts, and the materials required by LGPLv2.1 §6(a) where
applicable, at no more than the cost of physically performing source distribution.
Send requests to https://github.com/nsim-project/nsim-release/issues and
identify the image version or digest, platform, package name and full version.

LGPLv2.1 §4 covers distribution of the libraries and their corresponding source.
LGPLv2.1 §6(b) covers linking with replaceable, interface-compatible shared libraries.
License texts: /app/GPL-2.0.txt and /app/LGPL-2.1.txt
PC/SC builder packages and sources are tracked separately:
  /opt/nsim/pcsc/VERSIONS
  /opt/nsim/pcsc/sources/
  /opt/nsim/pcsc/licenses/SOURCE_OFFER.txt
EOF_OFFER

# edge 等非数字版本没有可可靠推导的稳定分支。精确配方仍以每行的提交为准。
branch=$(awk -F. 'NR == 1 && /^[0-9]+\.[0-9]+\.[0-9]+$/ { b=$1 "." $2 } END { if (NR == 1) print b }' "$root/etc/alpine-release")
if [ -n "$branch" ]; then
    echo "Alpine aports: https://gitlab.alpinelinux.org/alpine/aports/-/tree/$branch-stable"
fi
printf '\nP\tV\tA\tL\to\tc\n'
LC_ALL=C sort "$tmp"
