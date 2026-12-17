# Funniest 2030 Prediction
[![make.fun · u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/tungviperls-rgb/funniest-2030-prediction/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/tungviperls-rgb/funniest-2030-prediction/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

A one-line prediction for the year 2030, written for the make.fun
bounty "The Funniest 2030 Prediction in One Line".

Bounty: https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1

## The entry

> In 2030, my landlord's drone inspects my balcony, counts 3 basil
> pots, and raises rent $40 for the 'garden view.'

The joke is one scene with one reversal: future inspection tech meets
old-fashioned landlord greed, and the tenant's own three basil pots
get sold back to him as a premium amenity. The entry is 113 characters
and 113 bytes, inside the 160-character / 160-byte gate with margin.

## How to run

```bash
python3 main.py
```

By default the script writes `entry.txt` to `/output`. Set
`MAKEFUN_OUTPUT_DIR` to choose a different output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The script uses only the Python standard library. It validates that
the entry is a single line within the length gate, creates the output
directory if needed, writes `entry.txt` with mode 0644, and prints the
entry plus its character and byte counts.

## License

MIT — see [LICENSE](LICENSE).
