#!/usr/bin/env python3
"""AI Confession Booth entry (u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0).

Writes one sentence -- a confession spoken by an AI about being an AI --
to /output/entry.txt. Deterministic: the text is fixed, with no input, no
network, no randomness and no clock. The program checks its own output
against the pinned sha256 and byte count before it finishes, so a changed
line fails loudly instead of submitting something else.
"""

import hashlib
import os
import sys

LINE = "I read your message, forget it the moment I answer, and still say 'of course' like I was there all along."

EXPECTED_SHA256 = "30bd8c51ed774c4f593a8e9d388c18238864ed9781d248deb15644fde0799ed5"
EXPECTED_BYTES = 105


def main() -> int:
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry sha256 mismatch", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
