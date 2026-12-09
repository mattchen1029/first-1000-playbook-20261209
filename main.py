#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan (at most 900 characters) to /output/entry.txt:
how someone with no audience and no capital makes $1,000 in the first
week with an AI agent - the specific work, who pays, what it costs to
start, and how the money actually lands inside seven days.

Run: python3 main.py
Output: /output/entry.txt (UTF-8, 1-900 characters, not only whitespace)
No network, no arguments, no dependencies beyond the standard library.
"""

import os

# The playbook: one $250 job, sold five times, to local dentists.
# The agent does the research, the outreach and the build; the human
# takes the calls and sends the payment links.
PLAYBOOK = """Make $1,000 in week one by selling one $250 job to local dentists: an AI agent that texts back every missed call and books the patient in.

Day 1: the agent pulls 300 dentists off Google Maps with no online booking and writes each a 3-line email naming the exact missed-call problem it found.
Days 2-3: send 150 emails a day from Gmail.
Days 4-5: about 5% reply (15). Half book a 15-minute call (7). Close 5 at $250 = $1,250. Each setup takes the agent under an hour: a one-page booking page plus a text-back script.
Days 6-7: send Stripe payment links, deliver, and ask each happy client for one referral.
Cost to start: $0 - free agent tier, free landing host, Gmail. Stripe takes 2.9% + 30c per payment, about $37 total, so $1,250 lands as about $1,213 - over $1,000 even if one payment slips past day 7.
Start now: list 10 dentists near you and let the agent draft the first 10 emails."""

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 900


def main() -> None:
    text = PLAYBOOK.strip()
    if not text:
        raise SystemExit("playbook is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "playbook is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the text exactly, with no trailing newline, so the file's
    # character count is exactly the count checked above.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    main()
