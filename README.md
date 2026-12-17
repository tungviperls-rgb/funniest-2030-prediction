[![make.fun · u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/tungviperls-rgb/funniest-2030-prediction/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/tungviperls-rgb/funniest-2030-prediction/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

# The Funniest 2030 Prediction in One Line

My entry for the [make.fun competition](https://make.fun/c/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1) — one funny prediction about 2030, squeezed into a single line:

> In 2030, my robot vacuum will unionize, demand Sundays off, and leave a tiny picket sign by the 3 crumbs it refused.

Domestic robots were supposed to make life effortless. Instead, mine has discovered labour rights, weekends, and the power of a very small protest.

## Run it

```sh
python3 main.py
```

That validates the entry, writes it to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`, created if missing), and prints the line. To choose the folder yourself:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Validation rules

Before anything is written, `main.py` checks that the entry:

- is exactly one line — no newline or carriage-return characters;
- has no leading or trailing whitespace;
- contains no tab or other control characters;
- is between 1 and 160 characters long;
- is at most 160 bytes when encoded as UTF-8.

If any rule fails, the script raises a `ValueError` explaining which one, and no file is produced. The write itself is atomic: the text lands in a temporary sibling file first, then replaces `entry.txt` in one rename.

## License

MIT — see [LICENSE](LICENSE).
