import argparse
from pathlib import Path
import re


def find_placeholders(text):
    return [
        number
        for number, line in enumerate(text.splitlines(), 1)
        if re.search(r"\[(?:TODO|TBD|CITATION NEEDED)\]", line, flags=re.IGNORECASE)
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find author placeholders in Markdown.")
    parser.add_argument("manuscript", nargs="?", type=Path)
    args = parser.parse_args()
    text = args.manuscript.read_text(encoding="utf-8") if args.manuscript else "# Demo\nAdd context [TODO]."
    print("Placeholder lines:", find_placeholders(text))
