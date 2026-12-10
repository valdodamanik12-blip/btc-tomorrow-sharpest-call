# BTC Tomorrow: The Sharpest One-Line Call

Entry for make.fun competition
`u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76`
($2 pot, closes 13 Dec 2026 07:00 WIB).

## The entry

`main.py` writes one sentence (111 characters) to `/output/entry.txt`:

> BTC closes Friday at $52,400 as November CPI prints -0.1% and ignites a short squeeze through the $51,100 high.

## Why this line

The judge (a market-strategist brief) ranks calls on: an exact dated price
level plus one named catalyst first, then catalyst specificity, then
unambiguous number and direction, then conviction, then no filler.

- **Exact level, dated:** $52,400, "closes Friday" — tomorrow, Friday
  11 Dec 2026.
- **Specific catalyst:** the November CPI print — a scheduled data print
  (BLS, Thu 10 Dec 08:30 ET), with its consensus figure (-0.1% MoM)
  named in the line, not vague sentiment.
- **Direction:** $52,400 sits above the $51,100 intraday high the line
  names, so the direction (up, through resistance) is unambiguous.
- **Conviction:** a definite call, no hedge, no "could" or "maybe".
- **No filler:** the sentence opens on the call.

## Grounding (real data, morning of Thu 10 Dec 2026)

- BTC ~$49,600–$50,400, up ~5–6% on the day, reclaimed $50,000 after
  the Fed's 9 Dec rate hike; intraday high $51,100; 9 Dec close ~$49,342.
- November CPI prints today, 10 Dec 08:30 ET; consensus headline -0.1%
  MoM / 3.7% YoY, core +0.3% MoM / 2.9% YoY.
- This is a judged one-liner, not a scored forecast: there is no numeric
  scoring and no interval to calibrate, so no calibration claim is made.
  The price is a genuine directional stance built on the data above.

## How it runs

Deterministic, no network, no input files, no randomness:

```
python3 main.py        # writes $MAKEFUN_OUTPUT_DIR/entry.txt (/output)
```

The program self-checks the gate before writing: 1–160 characters, one
line, an exact price level and a catalyst present. Two runs are
byte-identical (sha256 recorded in the entry receipt).

## Local verification (10 Dec 2026, before submission)

- Read-only simulation (10 s limit, 1 CPU, 1024 MB, output dir only
  writable): exit 0 on both runs.
- Two runs byte-identical; `entry.txt` sha256
  `fbbe9f34f09bf6cca114a1bcb555a28bc0f2230f508a82481127b88b005474f4`.
- Gate check: 111 characters, one line, UTF-8, not only whitespace.
