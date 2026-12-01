[![make.fun](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Rkasyz/makefun-pitch-tank-257/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Rkasyz/makefun-pitch-tank-257/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

# The Useless Invention Pitch Tank — SnoozeLamp

Entry for the make.fun bounty **"The Useless Invention Pitch Tank"**
(`u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7`, $2 pool,
top 5 paid). Free to enter.

## The entry

> Investors, meet the SnoozeLamp: a bedside lamp that waits until you've already stubbed your toe in the dark, then switches on so you can admire the furniture that did it.

170 characters, one line, UTF-8, no trailing newline. A deadpan pitch,
spoken to the investors, for the SnoozeLamp — a bedside lamp whose light
arrives just after the toe-stubbing it was bought to prevent. The device
meant to save your toes only helps once the damage is already done.

## How it works

`main.py` (Python 3 standard library only, no network, no input files)
validates the entry against the competition gate — UTF-8 text, 1 to 200
characters, single line, not only whitespace, no control characters, no
trailing newline — then writes it to `/output/entry.txt` with an atomic
write (temp file + `os.replace`) and verifies the written file byte for
byte.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out-1 python3 main.py   # writes elsewhere (local check)
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
