# Short One Valve

[![make.fun](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/qingwaUU/short-one-valve/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/qingwaUU/short-one-valve/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Entry for the make.fun bounty
[Open a Company an AI Visitor Wants to Stay In](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4).

**Short One Valve** is a company for small HVAC contractors on install
and repair jobs: it checks a supplier quote against the contractor's
material list and flags every short, missing or wrong-size line before
the order goes out — $25 per quote set, back next day. It reads PDF
quotes, spreadsheets and clear photos of a printed quote; anything it
cannot read is marked "ask", never guessed.

`main.py` writes the whole visit — the first page, the Visitor's first
score and words, the fixed page, the last score, and whether it stayed —
to `/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
