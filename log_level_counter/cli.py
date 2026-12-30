"""Command-line interface: count log levels in a file or stdin."""

import argparse
import json
import sys

from .core import count_levels


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="log-level-counter",
        description="Count DEBUG/INFO/WARNING/ERROR/CRITICAL lines in a log.",
    )
    parser.add_argument("file", nargs="?", help="log file (default: stdin)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args(argv)

    if args.file:
        with open(args.file, encoding="utf-8", errors="replace") as handle:
            counts = count_levels(handle)
    else:
        counts = count_levels(sys.stdin)

    if args.json:
        print(json.dumps(counts))
    else:
        for level, count in counts.items():
            print(f"{level}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
