"""Swap-only cold email formula: change the [BRACKETS], send the rest untouched."""
import os
from pathlib import Path

ENTRY = """SWAP-ONLY COLD EMAIL — swap [BRACKETS] only; rest locked.
SUBJECTS (pick 1, max 4 words):
1. [Company]'s [trigger] gap
2. [6 hrs] at [Company]?
3. quick [pain] fix, [Name]?
OPENER (trigger you saw: hire/launch/post):
[Name] — saw [Company] [trigger: hired 3 reps]. Teams there lose [default 6 hrs/rep/week] to [pain].
BODY (locked numbers):
We help [peer type] cut [pain] from [6 hrs] to [40 min] in [14 days], without [new headcount]. Proof: [212 teams, median -38% in 30 days].
CTA (one step, no call):
Reply "send" for the 1-page [Company] teardown.
FOLLOW-UP (day 3, same thread):
[Name], closing the loop: teardown for you, or send it to [alt owner]? Either reply works.
FILLED: "Maya — saw Northwind hired 3 reps; teams there lose 6 hrs/rep/week to manual follow-up. We cut it to 40 min in 14 days. Reply 'send'?"
REJECT: "Hope you're well! Revolutionary synergy platform — demo Tuesday?" No trigger, no number: delete.
RULE: no trigger + no number = don't send. 90-sec fill, any product."""


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
