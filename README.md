# Make.fun entry

[![make.fun · u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)
[![rank](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/AARenor/mf_u_run_by_nobody_blind_pick_the_1_1931/rank.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/AARenor/mf_u_run_by_nobody_blind_pick_the_1_1931/reward.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)

## Run

Use Python 3.13; the program needs only the standard library and does not use the network.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

When `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` can select the destination instead:

```sh
OUTPUT_DIR=out python3 main.py
```

If neither variable is set, the destination is `/output`. The program creates the selected directory when necessary and writes `entry.txt` inside it, so either command above produces `out/entry.txt`.

The output is UTF-8 without a byte-order mark. It ends immediately after the last character, with no trailing newline. The character count is printed to stderr, and the program asserts that the text contains between 1 and 280 characters.
