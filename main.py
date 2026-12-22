"""The Christmas tree's complaint, written to /output/entry.txt."""

import os

LINE = (
    "I can't switch off these lights, straighten the leaning star, "
    "or set down weeks of ornaments — I stayed awake being Christmas "
    "so you'd wake up to it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
