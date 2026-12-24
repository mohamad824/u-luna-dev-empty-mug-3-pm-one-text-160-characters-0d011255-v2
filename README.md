# Empty Mug Rent Collector

A one-line text message from an empty coffee mug on a desk at 3 PM. The mug writes to its owner like a rent collector: coffee rent has been overdue since 9 AM, and unless a refill is sent now, the mug will turn the owner's afternoon into a coaster.

[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/mohamad824/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255-v2/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/mohamad824/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255-v2/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

## What it is

A single 149-character message, written in first person as the mug. It names 3 PM, mentions the empty desk and the overdue coffee rent, asks for a refill, and ends on the petty threat that turns the afternoon into a coaster. It has no hashtags, emoji, surrounding quotation marks, or internal line breaks.

## Run

Requires Python 3.8 or newer.

```sh
python3 -P -s main.py
```

The script creates `/output` if needed and writes exactly one line to `/output/entry.txt`. It is deterministic and exits nonzero if the message is empty, multi-line, quoted, over 160 characters, contains a hashtag, or contains non-ASCII characters. It also prints the message and its character count.

## Repository

mohamad824/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255-v2