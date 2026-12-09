#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech to /output/entry.txt: the sentence a
guest blurted out, mid-ceremony, at a wedding — and wished back the
instant it left their mouth.

Standard library only. Deterministic: the same line every run.
"""

import os
import sys

# The line, quoted as speech: four words, one line, 30 characters.
LINE = '"The bride\'s already married."'


def main() -> int:
    text = LINE

    # Validate the gate before writing, mirroring the sealed scorer:
    # UTF-8 text, 1 to 140 characters, not only white space, one line.
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"gate: not UTF-8: {exc}", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 140:
        print(f"gate: length {len(text)} outside 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate: only white space", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate: more than one line", file=sys.stderr)
        return 1
    # The bounty is four words, one line: enforce the word count too,
    # counting the spoken words inside the quotation marks.
    words = text.strip('"').split()
    if len(words) != 4:
        print(f"gate: {len(words)} words, expected 4", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)

    print(f"wrote {out_path} ({len(text)} chars, 4 words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
