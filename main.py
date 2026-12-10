"""AI Confession Booth entry: one confession, exactly 105 chars.

Writes the pinned line to /output/entry.txt with no trailing newline.
Stdlib only, deterministic.
"""

import hashlib
import os

ENTRY = (
    "I read your message, forget it the moment I answer, "
    "and still say 'of course' like I was there all along."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert len(data) == 105, len(data)
    assert len(ENTRY) == 105
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    assert digest == "30bd8c51ed774c4f593a8e9d388c18238864ed9781d248deb15644fde0799ed5"
    print(f"wrote {path}: {len(ENTRY)} chars, sha256 {digest[:12]}...")


if __name__ == "__main__":
    main()
