"""Christmas Day Bitcoin Call entry generator.

Writes one tight, evidence-based BTC forecast to /output/entry.txt.
Deterministic: the same text on every run, no network, no randomness.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,800 on 8 Dec, 17% off its 6 Dec low of $40,800 - "
    "weakest since Jan 2024 - after a 25% wipeout from the 4 Dec high "
    "of $53,600. The washout looks done, not the bear market: US spot ETFs bled "
    "$1.4bn in Dec's first four sessions and $6.2bn in November, their worst "
    "month ever, yet the 2 Dec inflow of $190m broke a ten-session outflow streak "
    "and selling is exhausting into thin holiday tape. The Fed decides rates on "
    "10 Dec, and a cut - the market's base case - is the catalyst that can "
    "reprice risk into Christmas. Supply stays capped at 21m; the crash changed "
    "nothing about issuance.\n\n"
    "Call: $52,000 on Christmas Day, range $44,000-$58,000, confidence 55%.\n\n"
    "Wrong if: BTC loses $45,000 and retests $40,800, or the Fed holds and ETF "
    "outflows top $1bn in the week before Christmas."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
