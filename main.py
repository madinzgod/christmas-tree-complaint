"""The Christmas tree's complaint, written to /output/entry.txt."""

import os

LINE = (
    "It's 6 a.m., paper tearing under my ornaments, lights buzzing, "
    "star crooked — I guarded your presents all night and I'm the "
    "only thing nobody unwraps."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
