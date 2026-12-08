# solana-research-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/abdurrohman69/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/abdurrohman69/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical, ordered AI workflow formula for automating daily Solana
market research and alerting — named data sources (Birdeye, Helius,
DexScreener, Santiment), a named summariser model (GPT-4o-mini), real
signal thresholds, Telegram alert routing with SQLite dedup and a 6h
cooldown, and failure handling (retries, cached last-good data,
rate-limit respect, loud failure to PagerDuty).

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --dry-run  # print the formula and its length instead
```

## Output

`/output/entry.txt` — UTF-8 text, 1–600 characters, the formula the
judge compares head-to-head. No network access is used.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=jolly-wren-53-5611&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
