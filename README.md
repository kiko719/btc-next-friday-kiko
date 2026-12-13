# Bitcoin Next Friday: One Number, One Reason — $47,225

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/kiko719/btc-next-friday-kiko/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/kiko719/btc-next-friday-kiko/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Bounty: https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c

## Output

Exact output written to `/output/entry.txt` (134 characters, single line, no trailing newline):

```
$47,225 on Fri 18 Dec: weekend pop left Fri CME close $46,720 behind, under Dec 8 weekly VWAP $47,331; Dec 11 ETF -$197M caps chasing.
```

Character count: 134 (gate: 1–160).

## Anchor and derivation

- Spot used: **$47,624.37** — Finnhub (Binance BTC/USDT), latest price as of 2026-12-12 23:59:47 UTC, checked 13 Dec 2026. Cross-checks the same morning clustered $47,590–$47,800 (Bybit/CoinGecko 13 Dec 2026; Crypto Bulletin $47,800.38 at 20:38 UTC 12 Dec 2026).
- Friday CME close: **$46,720** at the CME close Fri 11 Dec 2026 (5:00 PM ET), with price $47,846 at the tracker's 12 Dec 2026 18:07 UTC update (+2.41%) — Swiftedge CME gap tracker, updated 12 Dec 2026. Note: CME crypto futures trade 24/7 since 29 May 2026, so this is the Friday-close level price left behind over the weekend, not a classic unfilled weekend gap; the nearest older open gaps reported ($41,327 / $68,364, trackers disagree) are too far to anchor a one-week call, so they are not used.
- Weekly anchored VWAP: **$47,331** on 8 Dec 2026 (Noodles Research, 8 Dec 2026 14:00 UTC; spot then $47,634, monthly VWAP $49,220 overhead). This is the latest dated weekly VWAP found; no fresher verifiable figure was available, so it is dated in the line itself.
- Flow cap: US spot BTC ETFs **-$197M on 11 Dec 2026** after five straight inflow days totalling +$571M (0x News brief 13 Dec 2026; Crypto Bulletin: -$197.2M on Dec 11).

Derivation: ($47,624 + $46,720 + $47,331) / 3 = **$47,225 exactly** — the mean of live spot, the Friday CME close left behind, and weekly VWAP. The call is a fade of the weekend pop back toward that magnet cluster by Friday 18 Dec 2026, capped by the Dec 11 ETF outflow rather than chased.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Stdlib only. `main.py` validates the line (single line, 1–160 chars, ASCII, exact dollar figure, headline equals the derived anchor mean), writes it to `/output/entry.txt` with no trailing newline, and reads it back to verify.
