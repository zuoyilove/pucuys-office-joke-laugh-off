#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — a make.fun entry.

Writes one single-line joke about office life to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

Output contract (kit RULES.txt, gate): UTF-8 text, 1-200 characters,
not only whitespace, a single line. The judge (z-ai/glm-5.3-flash)
weighs, in order: (1) a one-line joke about office life; (2) a real
laugh on first read; (3) a fresh twist, not a recycled printer,
meeting or Monday punchline; (4) one tight line where every word
works; (5) speaks to anyone who has sat in an open-plan office this
year. Tie-breaks favour the smaller text, then the earlier receipt,
so the line is kept as short as the joke allows.
"""

import hashlib
import os
import sys

# The joke, written for this bounty. "Bring your whole self to work"
# is a real HR slogan; the punchline obeys it literally and hands in
# a resignation letter. No printer, no meeting, no Monday — the twist
# is the corporate phrase turned against itself, and every word earns
# its place: HR (the office voice), the quoted slogan (the setup), the
# resignation letter (the payoff). Original, not copied from any house
# anchor or from another entry in this bounty.
ENTRY = "HR said bring your whole self to work, so I brought my resignation letter."


def main() -> int:
    # Gate self-checks: the sealed scorer refuses anything outside 1-200
    # characters, so refuse to write a bad file rather than hand one in.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Judge brief: one line, office life at its centre (HR / the office);
    # no throat-clearing setup, no explained punchline; no hashtag or
    # stage direction. Kept short on purpose: the ranking tie-break
    # prefers the smaller text.
    assert "\n" not in ENTRY, "must be one line"
    assert "#" not in ENTRY and "[" not in ENTRY, "no hashtag or stage direction"
    assert "HR" in ENTRY and "resignation letter" in ENTRY, "setup and payoff present"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    data = ENTRY.encode("utf-8")
    # Read-back verification: the file the grader reads must be exactly
    # the text the asserts above approved — a write that silently
    # re-encoded or truncated the line would otherwise pass unnoticed.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt on disk differs from ENTRY"
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"md5 {hashlib.md5(data).hexdigest()} (read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
