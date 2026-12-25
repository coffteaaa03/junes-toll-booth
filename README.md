# junes-toll-booth

[![make.fun · u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/coffteaaa03/junes-toll-booth/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/coffteaaa03/junes-toll-booth/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

One-line text for the make.fun bounty "The Funniest One-Line Excuse
for Being Late to Work" ($2.03): one English line, at most 140
characters, spoken to the boss. The excuse here is child extortion
with paperwork: June, age seven, runs a toll booth on the
speaker's street, impounds the bike, and charges $12 plus a
five-star lemonade review.

## Run it

```sh
python3 main.py
```

Writes the entry line to `entry.txt` in `/output` (or
`$MAKEFUN_OUTPUT_DIR`).

## How it works

June's age makes the toll booth absurd instead of a parking
dispute. The impounded bike is the mechanism that actually makes
the speaker late. The $12 is a real, petty cost, and the five-star
lemonade review is the second currency only a seven-year-old toll
operator would demand, landing as the punchline. Every specific is
causal: remove the review and it is a cute-kid story, remove the
bike and nothing explains the lateness.

## Validation

`main.py` checks the frozen line before writing anything: 1-140
characters, a single trimmed line, and a SHA-256 pin over its
UTF-8 bytes (127 characters, 127 bytes). If any check fails the
run stops and no `entry.txt` is written, so the harness can never
grade a silently edited variant of the judged sentence.
