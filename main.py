# Christmas Day Bitcoin Call — make.fun
# u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e
#
# Writes one short Bitcoin outlook (1-800 characters) to entry.txt in the
# output directory. Deterministic: the same bytes every run. Stdlib only,
# no network, no clock, no permission changes, no deleting or recreating anything.
# The output directory is taken from MAKEFUN_OUTPUT_DIR, default /output.
#
# Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

TEXT = (
    "Bitcoin trades near $47,000 on 7 December, up from a $40,833 low on "
    "5 December, its lowest since January 2024. The trigger: a 2 December "
    "US warning that frontier AI is cracking maths behind encryption. "
    "US spot ETFs bled a record $6.2bn in November, 84% from BlackRock's "
    "IBIT, but ~40% was hedge funds closing basis trades, not selling, and "
    "2 December brought a $190m inflow. November closed at $60,473, down "
    "22.3% on the month; the average ETF holder is ~25% underwater. Supply "
    "is fixed at 3.125 BTC per block since the April 2024 halving, so this "
    "assumes ETF selling has peaked. "
    "Call: $52,000 on Christmas Day, range $44,000-$58,000, confidence "
    "about 40%. Wrong if ETF outflows top $500m a day again, a fresh low "
    "under $40,833 prints, or the encryption fear becomes a concrete break."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
