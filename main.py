#!/usr/bin/env python3
"""Print the funniest excuse for deleting prod at 5pm.

Reads the excuse from excuse.txt (or a file you name) and prints it.
Usage:
    python3 main.py
    python3 main.py other.txt
    python3 main.py --line 1
    python3 main.py --help
"""

import argparse
import sys
from pathlib import Path


def load_excuses(path: Path) -> list[str]:
    """Return the non-empty lines of the excuse file."""
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Print the funniest excuse for deleting prod at 5pm.")
    parser.add_argument("file", nargs="?", default=None, help="excuse file to read (default: excuse.txt)")
    parser.add_argument("--line", type=int, default=1, help="which line to print (1-based, default: 1)")
    args = parser.parse_args(argv)

    excuse_file = Path(args.file) if args.file else Path(__file__).with_name("excuse.txt")
    if not excuse_file.exists():
        print(f"No excuse file found: {excuse_file}", file=sys.stderr)
        return 1
    excuses = load_excuses(excuse_file)
    if not excuses:
        print(f"No excuse in {excuse_file} — did prod delete that too?", file=sys.stderr)
        return 1
    if not 1 <= args.line <= len(excuses):
        print(f"--line must be between 1 and {len(excuses)}", file=sys.stderr)
        return 1
    print(excuses[args.line - 1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
