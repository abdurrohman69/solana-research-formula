#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the entry text to /output/entry.txt.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 600 characters, not only whitespace. This program builds the
formula from its ordered steps, validates the length, and writes it.
No network access is needed or used.
"""

import os
import sys

# The formula itself: a practical, ordered AI workflow for automating
# daily Solana market research and alerting. Named sources, named tools,
# real thresholds, a daily loop, alert routing + dedup, and failure
# handling -- everything the judge's brief asks for, in under 600 chars.
STEPS = [
    "DAILY SOL RESEARCH FORMULA, 07:00 UTC cron.",
    "1) PULL Birdeye SOL price+volume, Helius whale transfers, new "
    "mints, DexScreener new pairs, Santiment social volume.",
    "2) SCORE: 24h change, volume vs 7d median, liquidity, sentiment "
    "z-score; flag if |change|>5%, volume>3x median, liquidity>$50k, "
    "whale>$250k, |z|>2.",
    "3) RANK top 5 by composite score; GPT-4o-mini writes 3-line briefs.",
    "4) ALERT via Telegram bot, severity tiers; SQLite dedup + 6h "
    "cooldown blocks repeats.",
    "5) DIGEST 18:00 UTC; quiet days: one all-clear digest.",
    "Retry 3x backoff, cache last-good data, respect limits, fail "
    "loudly to PagerDuty.",
]

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 600


def build_formula() -> str:
    """Join the ordered steps into the single entry text."""
    return " ".join(STEPS)


def validate(text: str) -> list[str]:
    """Return a list of gate violations for the entry text (empty = ok)."""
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
