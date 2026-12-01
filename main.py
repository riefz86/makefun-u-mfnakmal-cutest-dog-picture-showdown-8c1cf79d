#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — make.fun entry.

Copies the AI-generated cute dog portrait (entry.png, in this
repository) to /output/entry.png (or output/entry.png when /output
is not writable). The sealed gate needs a whole PNG or JPEG, at most
1 MiB and 1024 by 1024 pixels.
"""

import os
import shutil

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def check_png_signature(path):
    """Fail unless the file starts with the 8 PNG magic bytes."""
    with open(path, "rb") as f:
        header = f.read(8)
    if header != PNG_SIGNATURE:
        raise SystemExit(
            f"entry.png is not a PNG file: first 8 bytes are "
            f"{header!r}, expected PNG signature {PNG_SIGNATURE!r}"
        )


def check_png_dimensions(path, max_width=1024, max_height=1024):
    """Fail unless the PNG IHDR header is within the bounty size limit."""
    import struct

    with open(path, "rb") as f:
        data = f.read(33)
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk: not a valid PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > max_width or height > max_height:
        raise SystemExit(
            f"entry.png is {width}x{height}px, over the bounty limit of "
            f"{max_width}x{max_height}px"
        )
    if width != 1024 or height != 1024:
        raise SystemExit(
            f"entry.png is {width}x{height}px, expected 1024x1024px"
        )


def main():
    assert os.path.exists(SRC), "entry.png missing from repository"
    size = os.path.getsize(SRC)
    assert size <= 1048576, f"entry.png too big: {size} bytes"
    check_png_signature(SRC)
    check_png_dimensions(SRC)
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.png")
            shutil.copyfile(SRC, path)
            os.chmod(path, 0o644)
            copied = os.path.getsize(path)
            if copied != size:
                raise SystemExit(
                    f"copy verification failed: output is {copied} bytes "
                    f"but source entry.png is {size} bytes"
                )
            print(f"wrote {os.path.getsize(path)} bytes to {path}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.png to any output path")


if __name__ == "__main__":
    main()
