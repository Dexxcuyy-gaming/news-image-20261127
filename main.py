#!/usr/bin/env python3
"""news-image-20261127 entry program.

Copies the pre-built entry.png (drawn locally during the build with PIL)
to $MAKEFUN_OUTPUT_DIR/entry.png. Standard library only: no image
generation happens at run time, because the grader's Python has no Pillow.
"""
import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"error: {src} is missing", file=sys.stderr)
        return 1
    data = src.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print("error: entry.png does not start with the PNG magic bytes", file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print(f"error: entry.png is {len(data)} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(src, dest)
    if dest.read_bytes() != data:
        print("error: copied file differs from entry.png", file=sys.stderr)
        return 1
    print(f"ok: wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
