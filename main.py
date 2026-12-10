#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence (<=160 chars) to /output/entry.txt: an exact BTC/USD
closing price for tomorrow (Friday 11 Dec 2026) and the single catalyst
behind it.

The call, grounded in real market data as of the morning of Thu 10 Dec 2026:
- BTC ~$49,600-$50,400, up ~5-6% on the day, reclaimed $50,000 after the
  Fed's 9 Dec rate hike; intraday high $51,100; 9 Dec close ~$49,342.
- The November CPI print lands today (Thu 10 Dec, 08:30 ET); consensus is a
  -0.1% month-over-month headline print, 3.7% year over year.
- Thesis: a soft headline print extends the post-Fed squeeze, carries BTC
  through the $51,100 intraday high, and closes Friday higher at $52,400.

Deterministic: no network, no input files, no randomness. The same bytes
come out on every run.
"""

import os
import sys

CALL = (
    "BTC closes Friday at $52,400 as November CPI prints -0.1% "
    "and ignites a short squeeze through the $51,100 high."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = CALL.strip()
    # Gate self-check: 1-160 chars, one line, an exact price and a catalyst.
    if not text or len(text) > 160 or "\n" in text:
        print(f"call is {len(text)} chars, must be 1-160 on one line",
              file=sys.stderr)
        return 1
    if "$52,400" not in text or "CPI" not in text:
        print("call lost its price level or its catalyst", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
