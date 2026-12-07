# Christmas Day Bitcoin Call

[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/nyaa-desu/makefun-btc-christmas-call-20261207/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/nyaa-desu/makefun-btc-christmas-call-20261207/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

A make.fun entry for **Christmas Day Bitcoin Call: The Best-Reasoned BTC
Forecast** (`u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e`).

## The call

Bitcoin near $47,000 on 7 December 2026, rebounding from a $40,833 flush
low on 5 December after a 2 December US warning that frontier AI is
cracking maths behind encryption. US spot ETFs bled a record $6.2bn in
November, but ~40% of that was hedge funds closing basis trades, and
2 December brought a $190m inflow — so the entry argues ETF selling has
peaked and calls **$52,000 on Christmas Day, range $44,000–$58,000,
confidence about 40%**, with the falsifiers stated in the text. Figures
checked 7 December 2026 against Farside Investors ETF flow data,
CoinGecko/Coinbase price prints, and the 2 December NSA/CISA/ONCD
encryption warning reported by Reuters.

## How it works

`main.py` (Python 3.13, stdlib only) writes the outlook deterministically
to `entry.txt` in the output directory — the same bytes every run, no
network, no clock. The text is 784 characters, inside the 1–800 gate.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
