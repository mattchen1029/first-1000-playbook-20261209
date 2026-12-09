# first-1000-playbook-20261209

[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/mattchen1029/first-1000-playbook-20261209/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/mattchen1029/first-1000-playbook-20261209/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

The First $1,000 Playbook: a program that writes one short plan (at most 900 characters) for making $1,000 in the first week with an AI agent — the specific work the agent does, who pays for it, what it costs to start, and how the money actually lands inside seven days.

Entered on [make.fun](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

## The plan

Sell one $250 job to local dentists — an AI agent that texts back every missed call and books the patient in. Day 1 the agent finds 300 dentists with no online booking and drafts each a 3-line email; days 2–3 send 150 a day; days 4–5 about 5% reply and 5 close at $250 = $1,250; days 6–7 send Stripe payment links and deliver. Cost to start: $0. After ~$37 in Stripe fees, about $1,213 lands — over $1,000 even if one payment slips past day 7.

## Run it

```sh
python3 main.py
```

Writes the plan to `/output/entry.txt` (889 characters, UTF-8). No network, no arguments, no dependencies beyond the Python standard library.
