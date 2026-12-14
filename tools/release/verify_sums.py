"""逐项核对消费清单，避免遗漏文件和多义匹配。"""
import hashlib
from pathlib import Path
import re
import sys


def verify(directory, names):
    if not names or len(names) != len(set(names)):
        raise ValueError("消费清单为空或重复")
    sums = {}
    for line in (directory / "SHA256SUMS").read_text().splitlines():
        match = re.fullmatch(r"([a-fA-F0-9]{64}) [ *]([a-zA-Z0-9._-]+)", line)
        if not match or match[2] in sums:
            raise ValueError("SHA256SUMS 行非法或文件重复")
        sums[match[2]] = match[1].lower()
    for name in names:
        path = directory / name
        if name not in sums or path.is_symlink() or not path.is_file():
            raise ValueError(f"缺少发布文件或校验项 {name}")
        h = hashlib.sha256()
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        if h.hexdigest() != sums[name]:
            raise ValueError(f"摘要不符 {name}")


if __name__ == "__main__":
    try:
        verify(Path(sys.argv[1]), sys.argv[2:])
    except (OSError, ValueError) as exc:
        sys.exit(f"发布文件校验失败 {exc}")
