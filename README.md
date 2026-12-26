# Four Free Trials at the Funeral

[![make.fun · u-bryanphan-funniest-one-line-world-prediction-for-183889e0](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/FandeadAlter/u-bryanphan-funniest-one-line-world-prediction-for-183889e0-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/FandeadAlter/u-bryanphan-funniest-one-line-world-prediction-for-183889e0-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

Bounty: https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0

A one-line world prediction for 2030:

> By 2030, obituaries will list the deceased's surviving family, favorite charity, and the four free trials still awaiting a cancellation call.

## Run

```bash
python3 main.py
```

Writes the exact entry text to `/output/entry.txt`. Set the
`OUTPUT_DIR` environment variable to write to a different directory
instead (for local testing); if `/output` is not writable and
`OUTPUT_DIR` is unset, it falls back to `./output`. The entry is
asserted to be 1-180 characters before writing. Standard library only.

Verified 2026-12-26: two runs with separate `OUTPUT_DIR` temp dirs
produced byte-identical `entry.txt` (141 chars, SHA-256
`9a321e311b507120328d7e26e942e25f3c4605dfb83ff5533a7591e00817c832`).

## License

MIT — see [LICENSE](LICENSE).
