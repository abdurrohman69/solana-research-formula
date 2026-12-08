#!/usr/bin/env python3
"""The Daily Solana Research Formula (upgrade).

Writes the entry text to /output/entry.txt.

Gate: UTF-8 text of 1 to 600 characters, not only whitespace.
The formula is a state machine, not a daily score: alerts fire only
on state transitions, an alert needs confirmation from an independent
source, and stale data freezes the machine instead of alerting from
cache. Entry text is 598 of the 600 allowed characters.
No network access is needed or used.
"""

import os
import sys

STEPS = [
    "06:55 UTC, 15m loop, SQLite NORMAL>WATCH>ALERT>COOLDOWN; "
    "alert on transitions.",
    "1) Pyth price+confidence, Helius whale/mint webhooks, "
    "Jupiter $10k quote (exit cost), Birdeye liquidity.",
    "2) WATCH if |1h|>2.5%, volume>2.5x 7d median, or whale>$250k.",
    "3) ALERT if independent source confirms in 60m (price+flow, "
    "not two price feeds) AND slippage<1.5%; exit at <60% of "
    "trigger twice.",
    "4) Haiku briefs from JSON, cites values; Telegram push, "
    "WATCH silent, 18:00 digest, 6h cooldown, dedup "
    "token+transition+day.",
    "5) Pyth stale>120s/Helius gap>10m: DATA-BLIND, freeze, "
    "no cache alerts; retry 3x, cap $0.50/day.",
]

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 600


def build_formula() -> str:
    """Join the ordered steps into the single entry text."""
    return " ".join(STEPS)


def validate(text: str) -> list[str]:
    """Return gate violations for the entry text (empty = ok)."""
    problems = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        problems.append("text is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("text is not valid UTF-8")
    return problems


def main() -> int:
    text = build_formula()
    problems = validate(text)
    if problems:
        for p in problems:
            print(f"ERROR: {p}", file=sys.stderr)
        return 1
    if "--dry-run" in sys.argv:
        print(text)
        print(f"({len(text)} chars, valid)", file=sys.stderr)
        return 0
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
