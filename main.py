"""One Line From a Houseplant That Has Given Up."""

from pathlib import Path
import os

LINE = "You skipped every Tuesday behind your north blind; my dry pot feeds your vacuum."


def write_output(text: str) -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


def main() -> None:
    print(LINE)
    write_output(LINE)


if __name__ == "__main__":
    main()
