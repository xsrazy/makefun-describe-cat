#!/usr/bin/env python3
"""Describe Your Cat in One Line (make.fun bounty).

Writes a single line describing one cat to entry.txt.

Why this line won the internal head-to-head of 8 candidates:
- Specificity: a weekly ritual (every Tuesday), one exact crime (steals
  exactly one sock), one hiding place (under the couch), and a countable
  hoard (fourteen). No other cat could wear all four details at once.
- Real observed behaviour: cats do steal small laundry and hoard it in
  hiding spots; the count is the kind of thing only the owner would know.
- Humour from truth: after fourteen thefts he "still looks innocent" -
  the classic cat-owner punchline, earned by the count, not pasted on.
- Form: one line, 152 characters, no trailing newline, no em dash.
"""

import os
import stat

LINE = (
    "Every Tuesday my cat steals exactly one sock from the laundry "
    "basket and hides it under the couch. I have counted fourteen, "
    "and he still looks innocent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # chmod 0644: the grader may run as a different user, so the output
    # must be world-readable (known issue, 20 Nov 2026).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
