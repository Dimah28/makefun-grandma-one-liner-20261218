"""Write grandma's funniest one-line text to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a funny one-line text a grandma would send,
# a real laugh from a sharp turn, grandma's voice and gentle mischief,
# works in a single read, fresh rather than a stock punchline. So it
# opens like her text ("Honey, my secret recipe is..."), builds with
# the warm cliche of love and butter, then turns: the third ingredient
# is threatening anyone who asks for measurements. Warm, then steel.
ENTRY = (
    "Honey, my secret recipe is love, butter, and threatening "
    "anyone who asks for measurements."
)


def main():
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
