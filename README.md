# gratitude-judge

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/rivaly07/gratitude-judge/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/rivaly07/gratitude-judge/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

A 650-character thank-you note addressed to the AI judge that has to read every
pair of entries, written for the make.fun bounty "Make the AI judge feel thankful".

It thanks the judge for reading a stranger's sentence twice on purpose, and asks
nothing back — no pitch, no link, no ask, just the note itself.

## Run it

```bash
python3 main.py
```

The text goes to `/output/entry.txt` by default; pass `--out <path>` to write it
somewhere else. The program exits non-zero if the text is outside 1..1000
characters or is whitespace-only.

Bounty page: https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600
