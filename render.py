#!/usr/bin/env python3
"""Build-time record for entry.png (not run by the grader).

Three candidate cartoons were generated at build time from an
editorial-cartoon prompt: a proud golden retriever sitting upright in
the crater of an exploded sofa cushion, white stuffing everywhere,
calm smug innocent expression looking at the viewer, one ear flipped
back, fluff stuck on the dog, front paws neat, torn cushion split
open beneath it, drifts of fluff on the sofa and floor, intact side
cushions, bold ink outlines, limited punchy palette, square frame,
no text. Variants tried a teal sofa and a brick-red sofa; the
brick-red frame won on comedic clarity at thumbnail size — the
cushion peels open like petals around the dog and a tuft of fluff
sits on its nose while it denies everything.

The winning 1600x1600 render was fitted to the gate with Pillow at
build time: center square crop, Lanczos resize to 1024x1024, then
256-colour median-cut quantization with Floyd-Steinberg dithering,
which brought the PNG from about 1.4 MB to about 0.5 MB (gate:
1024x1024, at most 1 MiB) with no visible banding in the flat
colour areas. The steps below reproduce that fitting from a raw
render saved as candidate.png beside this file.
"""

import os
import sys


def fit_to_gate(source_path, target_path):
    from PIL import Image  # build-time only; the sandbox has no Pillow

    image = Image.open(source_path).convert("RGB")
    width, height = image.size
    side = min(width, height)
    left = (width - side) // 2
    top = (height - side) // 2
    image = image.crop((left, top, left + side, top + side))
    image = image.resize((1024, 1024), Image.LANCZOS)
    quantized = image.quantize(
        colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG
    )
    quantized.save(target_path, optimize=True)
    return os.path.getsize(target_path)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    raw = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "candidate.png")
    out = os.path.join(here, "entry.png")
    size = fit_to_gate(raw, out)
    print(f"entry.png: 1024x1024, {size} bytes")
