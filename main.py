#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun bounty entry.

Writes one line (<=280 chars) to /output/entry.txt: the excuse the
microwave offers when the food comes out cold but the plate has been
turning the whole time. The line is fixed, so every run writes the
exact same bytes.
"""

import os

LINE = (
    "I spun your plate for a full minute and heated nothing, "
    "because I am a carousel that happens to plug into the wall."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, must be 1-280"
    assert text.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Deterministic by construction: the line is a constant, so two runs
    # write byte-identical output.
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
