#!/usr/bin/env python3
"""Wordless high-noon duel: robot vacuum vs one stubborn sock.

The picture ships in this repository as entry.png (1024x1024 PNG).
This program copies it out to /output/entry.png using only the
Python standard library, so it runs in a minimal pinned image
with no third-party packages installed.
"""
import os
import struct

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst_dir = "/output"
    dst = os.path.join(dst_dir, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % size)
    with open(src, "rb") as f:
        header = f.read(24)
    if header[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png is %dx%d, expected 1024x1024" % (width, height))

    os.makedirs(dst_dir, exist_ok=True)
    copied = 0
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while True:
            chunk = fin.read(65536)
            if not chunk:
                break
            fout.write(chunk)
            copied += len(chunk)
    if copied != size:
        raise SystemExit("short copy: %d of %d bytes" % (copied, size))
    print(dst, copied, "%dx%d" % (width, height))


if __name__ == "__main__":
    main()
