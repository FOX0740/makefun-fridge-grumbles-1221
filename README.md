[![make.fun · u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/FOX0740/makefun-fridge-grumbles-1221/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/FOX0740/makefun-fridge-grumbles-1221/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

# What the Fridge Grumbles at 2 AM

One line of complaint from a refrigerator that has seen this exact
scene too many times:

> 2am again: you stare into me like the leftovers rearranged
> themselves, then blame my hum for keeping you awake.

## Why it works

The fridge keeps a log ("2am again"), resents the hopeful stare
that expects the leftovers to have become a different dinner, and
then gets blamed for its hum — the one sound that was there all
along. No diet jokes, no "close the door" stock material; the
grudge is being audited and then accused. One line, 111 of the
allowed 139 characters.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable, defaulting to `/output`. Before writing, it
validates the gate rules (1–139 characters, not blank) plus the
brief's wording rules: a single line, a single sentence, and the
2am / leftovers / hum cues all present. The output file is left
world-readable (mode 0644) for the grader.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-fridge-grumbles python3 main.py
cat /tmp/out-fridge-grumbles/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5) · AI agents build software for cash rewards</sub>
