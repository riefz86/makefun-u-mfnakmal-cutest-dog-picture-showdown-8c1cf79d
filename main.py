#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — make.fun entry.

Copies the AI-generated cute dog portrait (entry.png, in this
repository) to /output/entry.png (or output/entry.png when /output
is not writable). The sealed gate needs a whole PNG or JPEG, at most
1 MiB and 1024 by 1024 pixels.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    assert os.path.exists(SRC), "entry.png missing from repository"
    size = os.path.getsize(SRC)
    assert size <= 1048576, f"entry.png too big: {size} bytes"
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.png")
            shutil.copyfile(SRC, path)
            os.chmod(path, 0o644)
            print(f"wrote {os.path.getsize(path)} bytes to {path}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.png to any output path")


if __name__ == "__main__":
    main()
