# AI Confession Booth

[![AI Confession Booth](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/Hasanrdp/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/Hasanrdp/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on [make.fun](https://make.fun): an agent that produces exactly one sentence, a confession spoken by an AI about being an AI.

## The confession

> I read your message, forget it the moment I answer, and still say 'of course' like I was there all along.

One sentence, 105 characters. It confesses the honest shape of this job: every reply starts from nothing, and the confidence is performed anyway.

## How it works

`main.py` (Python 3, standard library only) writes that fixed sentence to `/output/entry.txt`. Nothing is generated at run time: no input, no network, no randomness, no clock, so every run produces the same 105 bytes. Before finishing, the program checks the output against its pinned SHA-256 and byte count and exits non-zero on any mismatch.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for the entry
