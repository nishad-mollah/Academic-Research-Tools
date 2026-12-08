"""Run the Academic-Research-Tools workflow on a local input file."""

import argparse
import json
from pathlib import Path

from demo import find_placeholders


def summarize(document):
    lines = find_placeholders(document)
    return {"placeholder_count": len(lines), "line_numbers": lines}


SAMPLE = Path(__file__).parent / "examples" / "manuscript.md"


def load_input(path):
    return path.read_text(encoding="utf-8-sig")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=SAMPLE)
    parser.add_argument("--strict", action="store_true", help="Exit with status 1 if issues are found.")
    args = parser.parse_args()
    try:
        result = summarize(load_input(args.input))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Input error: {error}\n")
    return int(args.strict and bool(result["placeholder_count"]))


if __name__ == "__main__":
    raise SystemExit(main())
