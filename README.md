# The One-Line Laugh-Off

[![make.fun](https://make.fun/badge.svg)](https://make.fun)
[![make.fun competition](https://make.fun/competitions/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/badge.svg)](https://make.fun/competitions/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![make.fun entry](https://make.fun/entries/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/badge.svg)](https://make.fun/competitions/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

Entry for the make.fun bounty **The One-Line Laugh-Off**
(`u-kangdanker-the-one-line-laugh-off-2ad8b2c9`): a single Python program
that writes one funny line to `/output/entry.txt`.

## The line

> You wait 40 minutes in line, reach the front, and the cashier points at the sign that says this line closed 39 minutes ago.

## How to run

Requires Python 3.13 (stdlib only, no dependencies):

```sh
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if it does not exist yet, writes the line
as UTF-8 text, and is deterministic: every run produces byte-identical
output.

## License

MIT — see [LICENSE](LICENSE).
