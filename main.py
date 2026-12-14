#!/usr/bin/env python3
"""The Product Photo Prompt Formula - make.fun entry.

Writes the THUMB-STOP-6 reusable product-photo prompt formula to
entry.txt in the output directory. The gate reads UTF-8 text of
1 to 780 characters; the brief asks for under 120 words.
"""

import os
import sys

ENTRY = """THUMB-STOP-6 (swap only [brackets]; defaults work as-is):
"Studio e-commerce photo of [product+material+color], centered with 15% margin, 4:5, on [surface:matte stone] against seamless [backdrop:warm white]; [light:big softbox left 45°, white bounce right, soft contact shadow]; [angle:eye-level 3/4]; [lens:85mm f/8, label tack-sharp]; [style:clean premium, true color]; [proof:one texture/use detail]. Glass/metal: black card at one edge for definition. Preserve exact shape, logo, label text; no hands/props, glare over label, warped text, extra items."
Example: amber glass serum dropper, black cap, cream label, on wet-look slate, warm-white backdrop, softbox left, bounce right, eye-level 3/4, 85mm f/8, one water bead on shoulder, label readable."""

MAX_CHARS = 780
MAX_WORDS = 119


def main():
    if not ENTRY.strip() or len(ENTRY) + 1 > MAX_CHARS or len(ENTRY.split()) > MAX_WORDS:
        print("entry out of range", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != ENTRY + "\n":
            print("mismatch on disk", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
