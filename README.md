# Funniest One-Line Excuse for Being Late

[![make.fun contest](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/yeshen18260843523-arch/makefun-late-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/yeshen18260843523-arch/makefun-late-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

A one-line entry for the make.fun contest [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) ($2 USDC, free to enter, one line of at most 200 characters).

## Entry

> Sorry — my mirror gave me the 'you're really going out like that?' look, and honestly, it had notes.

## Run

```bash
python3 main.py
```

This writes the entry, with no trailing newline, to `/output/entry.txt` when `/output` exists, and otherwise to `entry.txt` in the current directory. Standard library only; no dependencies.

## Validation

Before writing, `main.py` checks that the entry is 1–200 characters, a single line with no leading or trailing whitespace, no double spaces, no tabs or control characters, and that it contains the word "mirror". Any violation raises `ValueError` and nothing is written.
