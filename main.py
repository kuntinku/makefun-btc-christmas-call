#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

Writes a short English Bitcoin outlook ending in a concrete Christmas Day
2026 price call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13 standard library only. No network, no secrets.

Reasoning (market data as of 2026-12-07 ~04:40 UTC):
- BTC ~$47,150 (range $46,900-$47,300); Dec 6 close ~$46,400-$47,200.
- Up ~7% in 24h; down ~37% in 30 days, ~-47% year to date, ~-21% in 7 days.
- Dec 7 range so far $45,867-$47,509. Christmas Day is 18 days out.
- The +7% bounce after a -37% month is a relief rally inside a damaged
  trend, not evidence of a fresh bull leg: sharp selloffs rarely reverse in
  a straight line, and thin year-end holiday liquidity cuts both ways.
- The call is a modest continued recovery: +6% from here to $50,000 by
  Dec 25, well inside the recent daily range's volatility, with a wide
  range ($44,000-$56,000) and low confidence (40%) because the trend is
  still down and one more ETF-outflow week or a break of $42,000 support
  would flip the call to ~$38,000.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades near $47,150 on 7 December, up about 7% in 24 hours after "
    "touching $45,867, but still down roughly 37% over 30 days and 47% year to "
    "date. The bounce is a relief rally inside a damaged trend: a sharp selloff "
    "rarely reverses in a straight line, and thin year-end holiday liquidity "
    "can cut both ways. What decides Christmas Day is checkable: whether spot "
    "ETF flows turn net positive again, whether funding rates stay near neutral "
    "instead of overheating, and whether $45,000 holds as support. Call: BTC "
    "closes Christmas Day 2026 at $50,000, range $44,000-$56,000, confidence "
    "40%. Wrong if BTC breaks below $42,000 on heavy volume or ETF outflows run "
    "for a second straight week - then $38,000 is the likelier close."
)


# The competition gates entry.txt at 1-800 characters. Enforced here so
# an over-long call fails loudly at build time, not silently on the server.
MAX_CHARS = 800


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry is {len(text)} characters, must be 1-800", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
