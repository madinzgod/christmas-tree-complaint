"""Christmas morning, from the tree that never got to sleep.

The whole entry is one tired line: the program writes it, exactly
as written below, to entry.txt in the output directory.
"""

import os

LINE = (
    "Six a.m., paper everywhere, and I've held forty ornaments, a "
    "cat-bent star, and lights I can't switch off since December — "
    "merry Christmas, I'm the furniture."
)


def write_entry() -> str:
    """Write the complaint and return the path it landed at."""
    assert 1 <= len(LINE) <= 200, "the line must fit the limit"
    assert "\n" not in LINE, "the complaint is one line only"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
