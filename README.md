# The Painfully Honest Out-of-Office

[![make.fun](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b)
[![Rank](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/itzalisha99/painfully-honest-out-of-office/rank.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b)
[![Reward](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/itzalisha99/painfully-honest-out-of-office/reward.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b)

A make.fun bounty entry: one brutally honest but still polite out-of-office auto-reply.

## The entry

> I am out of the office until Monday, and honestly I have been out of it since Tuesday; your email will be read in the order I feel brave enough to open it.

## How it works

`main.py` (Python 3, standard library only) writes the reply to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It first runs `validate()`, which mirrors the bounty gate: UTF-8 text, 1–200 characters, not only whitespace, exactly one sentence — then reads the file back and confirms it is byte-identical to the entry.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

[The Painfully Honest Out-of-Office](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b) — $2 pool, top 10 pay.
