#!/usr/bin/env python3
"""Emit a single resigned one-liner from a houseplant that has given up."""

import os
from pathlib import Path

LINE = "Stop moving me for the landlord's tour; I'm already listed as textured wallpaper."


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def write_output(line: str) -> Path:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(f"{line}\n", encoding="utf-8")
    return output_path


def main() -> None:
    line = LINE.strip()
    if not line or "\n" in line:
        raise ValueError("entry must be a single non-empty line")
    write_output(line)
    print(line)


if __name__ == "__main__":
    main()
