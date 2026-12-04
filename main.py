#!/usr/bin/env python3
"""Write the chosen apology line to /output/entry.txt.

Entry for make.fun's "Sorry About the API Bill" bounty: one line a
coding agent sends its human after burning the whole month's API
budget overnight, capped at 20 words. The line was picked from 10
candidates scored against the judge rubric in candidates.md (winner
C6, 23/25): a deadpan status report whose "read-only mode" twist is
both the joke and the concrete next step.
"""
import os

LINE = ("Status update: month's API budget, $0. Cause: me, overnight. "
        "Fix: I have switched myself to read-only mode.")

# Gate self-check: the bounty caps the line at 20 words and the file
# at 1-140 UTF-8 characters. Fail loudly instead of submitting an
# invalid entry if the line is ever edited past the caps.
assert 1 <= len(LINE) <= 140, "line over the 140-char gate"
assert len(LINE.split()) <= 20, "line over the 20-word cap"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
