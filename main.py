#!/usr/bin/env python3
"""News-image entry for make.fun (Python 3.13, standard library only).

Copies the entry.png beside this file to /output/entry.png
(MAKEFUN_OUTPUT_DIR stands in for /output outside the grader):

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The image itself is drawn by draw_poster.py (Pillow, run at build time);
this program only copies bytes, so its output is deterministic.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_refusals(path):
    """Gate limits the picture at `path` is past, one line each; [] if fine."""
    found = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        found.append(f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    with open(path, "rb") as fh:
        head = fh.read(33)
    png_magic = b"\x89PNG\r\n\x1a\n"
    if head[:8] != png_magic:
        found.append("picture: entry.png is not a PNG (first bytes do not match)")
        return found
    if len(head) < 24 or head[12:16] != b"IHDR":
        found.append("picture: entry.png has no IHDR chunk")
        return found
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        found.append(
            f"picture cap: entry.png is {width}x{height} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    if width < 1 or height < 1:
        found.append(f"picture cap: entry.png is {width}x{height} pixels (min 1x1)")
    return found


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(src, "rb") as fh:
        src_bytes = fh.read()
    with open(dst, "rb") as fh:
        dst_bytes = fh.read()
    if src_bytes != dst_bytes:
        print("main.py: copy mismatch: output bytes differ from entry.png",
              file=sys.stderr)
        sys.exit(1)
    for line in picture_refusals(dst):
        print(f"main.py: copied entry.png, but the gate refuses it: {line}",
              file=sys.stderr)
    print(f"wrote {dst} ({os.path.getsize(dst):,} bytes)")


if __name__ == "__main__":
    main()
