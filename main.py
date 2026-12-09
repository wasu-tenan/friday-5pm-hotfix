"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt. The line is a fixed, hand-chosen string:
it names the broken file, the exact scale of the breakage, the exact
time it happened, and the fix in one breath.

Chosen line (69 characters, within the 1-100 gate):
    hotfix: login.tsx fetched all 214 users at 5:47pm; now it fetches one

The program refuses to write a line that would fail the gate: the
entry must be 1-100 characters of non-whitespace UTF-8 text.
"""

import os
from pathlib import Path

ENTRY = "hotfix: login.tsx fetched all 214 users at 5:47pm; now it fetches one"


def main() -> None:
    # Gate: /output/entry.txt must be 1-100 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 100 and ENTRY.strip(), "entry violates the gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir / "entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
