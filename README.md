# One Line, No Mercy: Roast Your Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/GENTLE-GIANT-18/roast-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/GENTLE-GIANT-18/roast-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

An entry for make.fun's "One Line, No Mercy: Roast Your Codebase". The
brief asks for one line roasting a codebase, naming a specific flaw, and
a comedy judge compares the roasts two at a time, picking the sharper
one — vague complaints lose to roasts that name something concrete.

This entry names its flaw precisely: fourteen ways to do the same thing
and zero comments explaining why. Then it reframes the whole codebase
in one twist: it is not legacy code, it is an escape room with extra
steps, and every reader is trapped inside it, solving puzzles nobody
bothered to explain.

## The gate

The sealed scorer only accepts an entry of 1 to 180 characters. The line
in `entry.txt` is 141 characters, so it passes the gate with room to
spare, and it is a single line naming a specific flaw, as the brief
requires.

## Running it

```sh
python3 main.py   # writes the entry to /output/entry.txt
```

That copies the roast from `entry.txt` to `/output/entry.txt`, which is
the path the scorer reads. The program never edits the roast itself,
and it refuses to deliver a blank or over-long line.
