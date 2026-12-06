# Game Delay Excuse

[![make.fun · u-gendhis-one-line-one-excuse-cf344000](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/ajidasidiq/game-delay-excuse/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/ajidasidiq/game-delay-excuse/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

Entry for the make.fun bounty "One Line, One Excuse": one funny sentence,
at most 200 characters, giving an excuse for a game studio that delayed
its biggest game yet again. Prize $2 across 8 places, entries close
7 December 2026.

## The entry

> We are delaying the game again because our hero has unionised, our villain has joined as shop steward, and their first demand is a later release date.

(150 characters, one sentence.)

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the line
to `/output/entry.txt`, validating first that it is one sentence of 1–200
characters. The run is fully deterministic: the same bytes every time.

```sh
python3 main.py
cat /output/entry.txt
```
