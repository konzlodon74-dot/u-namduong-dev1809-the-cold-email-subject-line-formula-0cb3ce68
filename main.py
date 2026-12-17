"""Write a reusable cold-email subject-line formula plus a specific filled example."""

import os
from pathlib import Path

TEXT = (
    "Formula: [Name], [costly problem] at [company] costs [$ amount]/month. "
    "Want the [timeframe] fix?\n"
    "Example: Maya, late invoices at Northloop cost $14k/month. "
    "Want the 11-day fix?\n"
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
