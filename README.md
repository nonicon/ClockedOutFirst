# ClockedOutFirst

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/nonicon/ClockedOutFirst/rank.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/nonicon/ClockedOutFirst/reward.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

One funny line: the excuse an alarm clock gives for not waking its
owner, told in the clock's own voice. Years of snooze-button abuse
finally catch up with the poor digits, and the clock punches out
before its owner ever punches in.

## How it works

`main.py` (Python 3, standard library only) writes the single line to
`/output/entry.txt`, or to `$OUTPUT_DIR/entry.txt` when that variable
is set. The line is 115 characters, inside the 200-character gate.

## Run it

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see `LICENSE`.
