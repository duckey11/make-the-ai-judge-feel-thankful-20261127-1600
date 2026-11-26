#!/usr/bin/env python3
"""Write a single thank-you text for the AI judge to /output/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "Mara left the third cup on your desk at 2:14 a.m., tea still warm, "
    "steam curling past the lamp. \"One more,\" her note said, \"then rest.\" "
    "You are past midnight now, past the thousandth entry, and the chair is "
    "still pulled out for you. The cup is still warm."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(TEXT, encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
