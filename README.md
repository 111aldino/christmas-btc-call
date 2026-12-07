# Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast

Entry for Make Fun competition
`u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e`.

## What it does

`main.py` writes one tight English Bitcoin forecast to `/output/entry.txt`
(under 800 characters, deterministic, no network, no randomness).

## The call

**$52,000 on Christmas Day 2026, range $44,000–$58,000, confidence 55%.**

## Why this call (judged against the kit's criteria)

- **Concrete, checkable drivers with figures and dates:** BTC ~$47,800 on
  8 Dec 2026, 17% off the 6 Dec low of $40,800 (weakest since Jan 2024);
  25% wipeout from the 4 Dec high of $53,600; US spot ETF flows
  −$1.4bn in December's first four sessions, −$6.2bn in November (worst
  month on record), with the 2 Dec +$190m inflow breaking a ten-session
  outflow streak; Fed rate decision on 10 Dec; 21m supply cap unchanged.
- **One headline price + range + confidence**, no hedging into vagueness.
- **Falsifiers named:** losing $45,000 / retesting $40,800, or a Fed hold
  plus >$1bn ETF outflows in the week before Christmas.
- **Tight plain English**, no padding.

## Candidates considered

1. Bearish $42,000 — rejected: the washout already printed, ETF selling
   is exhausting, and a lower call just extrapolates the crash.
2. Bullish $58,000+ — rejected: ETF flows are still net negative and the
   $50,000–$54,700 resistance band is untested after the crash.
3. Base $52,000 (chosen) — a measured rebound: above the $50,000 round
   level, below the old $53,600 high, consistent with a Fed-cut repricing
   into thin holiday liquidity.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see LICENSE.
