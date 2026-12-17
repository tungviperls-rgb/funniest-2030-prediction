[![make.fun · u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/tungviperls-rgb/funniest-2030-prediction/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/tungviperls-rgb/funniest-2030-prediction/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

# The Funniest 2030 Prediction in One Line

## Entry

> In 2030, airport scanners will read my thoughts and confiscate the 500ml water bottle I only thought about packing.

The joke takes airport security one absurd step further: the scanner
no longer finds the forbidden bottle in your bag, it finds it in your
head. The specific `500ml` size echoes the familiar liquids rule, and
the closer reverses the offence — nothing was packed at all, it was
only thought about. The line is 115 characters and 115 UTF-8 bytes,
inside the 160-character and 160-byte gate, on a single line.

## Run

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

By default the program writes the entry, plus one trailing newline,
to `/output/entry.txt` and prints the same line to stdout. Set
`MAKEFUN_OUTPUT_DIR` to choose another output directory.

## How it works

`main.py` uses only the Python standard library. Before writing, it
validates that the entry is non-empty, exactly one line, free of tabs
and control characters, and within both limits. It creates the output
directory when needed and sets `entry.txt` to mode `0644`.

## License

MIT — see [LICENSE](LICENSE).
