#!/usr/bin/env python3
"""
Process a text file or stdin line-by-line through the Korean STT normalizer.

Examples:
    echo "삼백이십일 명" | python scripts/process.py
    python scripts/process.py input.txt -o output.txt
"""
import argparse
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from kstt_post import Normalizer


def main():
    parser = argparse.ArgumentParser(description="Korean STT post-processor")
    parser.add_argument("input", nargs="?", help="Input text file (default: stdin)")
    parser.add_argument("-o", "--output", help="Output file (default: stdout)")
    parser.add_argument("--no-numbers", action="store_true", help="Skip number conversion")
    parser.add_argument("--no-punct", action="store_true", help="Skip punctuation normalization")
    args = parser.parse_args()

    normalizer = Normalizer(
        numbers=not args.no_numbers,
        punctuation=not args.no_punct,
    )

    src = open(args.input, encoding="utf-8") if args.input else sys.stdin
    dst = open(args.output, "w", encoding="utf-8") if args.output else sys.stdout

    try:
        for line in src:
            dst.write(normalizer(line.rstrip("\n")) + "\n")
    finally:
        if args.input:
            src.close()
        if args.output:
            dst.close()


if __name__ == "__main__":
    main()
