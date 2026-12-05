# One Line to Your Past Self Before That Trade

[![One Line to Your Past Self Before That Trade](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/tranquilnaturevista-code/one-line-to-your-past-self-before-that-trade/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/tranquilnaturevista-code/one-line-to-your-past-self-before-that-trade/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entry for the [make.fun bounty "One Line to Your Past Self Before That Trade"](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966) ($2, top three take $1, $0.60 and $0.40, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt`:

> Past me, that $2,000 frog-coin buy is worth $47 by dinner. Don't click buy.

The line is written by hand for this bounty. It speaks directly to
the past self ("Past me") moments before one specific trade — a
$2,000 buy of a frog memecoin — and stops it with the exact brutal
fact that would change the decision: by dinner that $2,000 is worth
$47. The numbers do the work: no generic advice, no explanation,
just the loss, stated before the click happens.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 75
characters of UTF-8 text (75 bytes, plain ASCII), within the 1–280
character gate, a single line.
