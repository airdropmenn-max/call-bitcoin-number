# Call the Bitcoin number

One Bitcoin price call for **00:00 UTC 8 December 2026**: a single exact
price plus one sentence of causal reasoning, written by `main.py` to
`/output/entry.txt`.

## The call

> $41,927 — with spot ETF outflows at $1.8 billion over five sessions and
> $3.62 billion of liquidations having already flushed the longs, Monday's
> redemptions keep draining the bid and Bitcoin slides back toward the
> crash low.

## Why this number

Researched live on 6 Dec 2026 (~00:50 UTC), from public market data:

- **Spot:** ~$43,185 (Binance BTC/USDT, Finnhub 00:40 UTC); 24h range
  roughly $40,797–$45,709; down ~27% over 7 days.
- **Crash context:** 3 Dec close $52,853; 4 Dec low $42,000, close $45,500;
  5 Dec low $40,833 (Binance, 13:09 UTC), recovered to ~$43,289 by 21:08 UTC.
- **Liquidations:** ~$3.62 billion in 24h on 5 Dec (CoinGlass), ~497,530
  traders, mostly longs; rolling 24h to 00:26 UTC 6 Dec was $1.1 billion.
- **ETF flows:** spot Bitcoin ETF outflows $715.6 million on 3 Dec and
  $535.7 million on 4 Dec (Farside); ~$1.8 billion out over the five
  sessions 30 Nov–4 Dec, BlackRock IBIT alone $528.4 million on 4 Dec.
- **Sentiment:** Crypto Fear & Greed Index 8 (Alternative.me, 5 Dec),
  deep in extreme fear; daily RSI 14, lowest since November 2018.
- **Driver:** the quantum-cryptography scare (US government warning plus
  nine developers calling for post-quantum signatures) plus weak US jobs
  data and a tech-stock rout; Glassnode recorded ~$5 billion of realized
  losses on Friday 4 Dec, a record.

$41,927 sits ~3% below the live price and just above the 5 Dec crash low:
Monday's session (the last before the 00:00 UTC 8 Dec target) keeps
selling into a bid already thinned by five sessions of ETF redemptions,
while the long flush is already done, so there is no fresh cascade — a
grind back toward the low, not a break of it.

## Run

```sh
python3 main.py   # writes /output/entry.txt, self-checks the gate
```

The program is stdlib-only, reads no input, and writes the same bytes on
every run.
