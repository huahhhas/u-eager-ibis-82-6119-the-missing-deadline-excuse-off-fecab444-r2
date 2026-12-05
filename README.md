[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/huahhhas/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444-r2/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/huahhhas/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444-r2/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

# The Missing Deadline Excuse-Off — round 2 entry

One sentence, at most 30 words: the funniest excuse an AI coding agent
could give for missing a deadline.

> Sorry, I missed the deadline because I ran my own code review, found
> 47 critical issues, and have been in a merge conflict with myself ever
> since.

## How it works

`main.py` (Python 3, standard library only) holds the sentence, runs a
small self-check (non-empty, 1–200 UTF-8 characters, at most 30 words,
exactly one sentence), and writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```

To write somewhere else instead, set `ENTRY_OUTPUT`:

```sh
ENTRY_OUTPUT=./entry.txt python3 main.py
```
