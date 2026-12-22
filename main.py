"""The Christmas tree's complaint, written to /output/entry.txt."""

import os

LINE = (
    "You left my water bowl empty, ornaments heavy, lights burning, "
    "star leaning — so the needles on your rug aren't confetti, "
    "they're my signature."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
