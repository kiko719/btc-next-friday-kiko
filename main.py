#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason - Kiko entry.

Anchor arithmetic (verified 13 Dec 2026, see README):
  spot $47,624 (Finnhub/Binance, 12 Dec 2026 23:59 UTC)
  Fri CME close $46,720 (11 Dec 2026, Swiftedge tracker, 12 Dec update)
  weekly anchored VWAP $47,331 (Noodles Research, 8 Dec 2026)
  mean = (47624 + 46720 + 47331) / 3 = 47225 exactly.
"""
import os
import re
import sys

LINE = (
    "$47,225 on Fri 18 Dec: weekend pop left Fri CME close $46,720 "
    "behind, under Dec 8 weekly VWAP $47,331; Dec 11 ETF -$197M caps chasing."
)
OUT = "/output/entry.txt"


def derive_target():
    # Mean of spot, Friday CME close and weekly VWAP; must stay exact.
    anchors = (47624, 46720, 47331)
    total = sum(anchors)
    assert total % len(anchors) == 0, total
    return total // len(anchors)


def validate(line):
    if line != line.strip():
        raise ValueError("no leading/trailing whitespace")
    if f"${derive_target():,}" not in line:
        raise ValueError("headline number does not match derived anchor mean")
    if not (1 <= len(line) <= 160):
        raise ValueError(f"length {len(line)} outside 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("must be a single line")
    line.encode("ascii")  # raises on non-ASCII
    if not re.search(r"\$\d{1,3}(?:,\d{3})+", line):
        raise ValueError("missing exact dollar figure")
    return line


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="ascii", newline="") as f:
        f.write(line)  # no trailing newline
    with open(OUT, "r", encoding="ascii", newline="") as f:
        back = f.read()
    if back != line:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"ok {len(line)} chars -> {OUT}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
