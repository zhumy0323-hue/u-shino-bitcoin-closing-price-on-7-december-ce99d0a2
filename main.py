"""Bitcoin closing price on 7 December: one precise call plus one reason.

Price basis (checked 2026-12-07 ~07:11 CST, before writing):
- Binance BTC/USDT spot ~$46,301 via data-api.binance.vision
  (api.binance.com itself geo-blocks this machine); CoinGecko $46,251 and
  Coinbase $46,270 agree within ~$50.
- Daily candles: Dec 2 close $58,935, Dec 3 $52,853, Dec 4 $45,500,
  Dec 5 $43,079 after an intraday low of $40,833; Dec 6 ran $42,939-$47,314.
- The call: the washout low holds, buyers reclaim the $47,314 intraday high,
  and the close lands just above it.
"""

import os

CLOSE_PRICE = 47380
INTRADAY_HIGH = 47314
CAPITULATION_LOW = 40833
RECLAIM_LEVEL = 45500


def entry_text() -> str:
    return (
        f"Bitcoin closes December 7 at ${CLOSE_PRICE:,}, reclaiming the "
        f"${INTRADAY_HIGH:,} intraday high after the ${CAPITULATION_LOW:,} "
        f"capitulation low flushed leveraged longs and spot buyers stepped "
        f"back in above ${RECLAIM_LEVEL:,}."
    )


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
