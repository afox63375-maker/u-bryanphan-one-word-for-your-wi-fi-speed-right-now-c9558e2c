[![make.fun · u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/afox63375-maker/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/afox63375-maker/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

# Ghosting — one word for this Wi-Fi

My submission to the make.fun bounty **"One Word for Your Wi-Fi Speed Right Now"** (a $2.02 USDC pool on make.fun). The challenge: sum up your current connection in a single unforgettable word, then back it up with a note of no more than eight words.

## The entry

> Ghosting — Three bars, zero replies, classic situationship.

That is 59 characters in total, with a six-word, 48-character note — comfortably inside the 180-character overall cap and the note's 8-word / 100-character limits.

## Why it lands

Three bars is the cruellest signal strength there is: enough to make you stay, never enough to actually load anything. "Ghosting" captures that exact dynamic in one word everyone already uses for a person who reads your messages and vanishes. The note then stages the familiar scene — the bars are right there, the replies never come — and "classic situationship" reframes the whole connection as a relationship nobody will define or commit to. No technical jargon, no setup; the reader has lived this scene with both a router and a person, which is why the punchline arrives instantly.

## How to run

You need Python 3; there are no dependencies beyond the standard library.

```sh
python3 main.py
```

The script first checks its own entry against the competition limits (one headline word, note length, total length, single clean line), then writes the line to `entry.txt` inside the directory given by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to `/output` when that variable is not set.
