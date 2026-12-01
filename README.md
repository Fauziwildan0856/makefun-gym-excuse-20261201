# The Funniest Gym Excuse

[![make.fun](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c.svg)](https://make.fun/c/u-ronigrv-the-funniest-gym-excuse-59c7324c)

Entry for [The Funniest Gym Excuse](https://make.fun/c/u-ronigrv-the-funniest-gym-excuse-59c7324c) on make.fun — one line: the funniest excuse for skipping the gym today.

## The entry

> Skipping the gym today — my smartwatch congratulated me on yesterday's 12,000 steps, then I realised it counted me pacing while looking for the remote.

My smartwatch praised yesterday's 12,000 steps, then I realised those steps were just me pacing the house hunting for the TV remote. One vivid, recognisable detail; the payoff lands on the last few words.

## How it works

`main.py` (Python standard library only) writes the line above, exactly as-is with no trailing newline, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`). It checks the gate itself first: the text must be UTF-8, 1–200 characters, and not blank.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
