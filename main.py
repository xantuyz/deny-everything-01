#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

The cartoon was rendered at build time and ships beside this file as
entry.png (1024x1024, under the 1 MiB gate). The grading sandbox has
no imaging libraries installed, so this program is standard-library
only: it copies the finished picture into the output directory and
verifies what landed there.
"""

import hashlib
import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def pick_output_dir(argv):
    """argv[1] wins, then MAKEFUN_OUTPUT_DIR, then the harness default."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def png_dimensions(blob):
    """Read width/height from the IHDR chunk without decoding pixels."""
    if len(blob) < 24 or not blob.startswith(PNG_SIGNATURE):
        raise ValueError("not a PNG file")
    if blob[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR first chunk")
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    return width, height


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        picture = fh.read()

    width, height = png_dimensions(picture)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(f"entry.png is {width}x{height}, want 1024x1024")
    if len(picture) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(picture)} bytes, over 1 MiB")

    out_dir = pick_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    # Guard: when the output dir is this very folder, the picture is
    # already in place; copyfile onto itself would raise SameFileError.
    if os.path.abspath(target) != os.path.abspath(source):
        shutil.copyfile(source, target)

    with open(target, "rb") as fh:
        landed = fh.read()
    if png_dimensions(landed) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit("landed entry.png has the wrong dimensions")
    if len(landed) > MAX_BYTES:
        raise SystemExit("landed entry.png is over the 1 MiB gate")
    if hashlib.sha256(landed).hexdigest() != hashlib.sha256(picture).hexdigest():
        raise SystemExit("copied entry.png does not match the source bytes")
    print(f"wrote {target}: {len(landed)} bytes, {width}x{height}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
