#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one line to /output/entry.txt: an AI agent's excuse for why it
cannot work on a Monday, 160 characters or fewer.

Candidates were sparred against the published judge brief (humour
first, then freshness, then fit to a machine that runs on tokens and
context windows, then economy). The field already leans on knowledge
cutoffs, token resets and context-window amnesia, so the final line
uses a fresher agent-only mechanism: weekend context compaction and
the summary it leaves behind.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# Draft candidates considered, in sparring order. Each is a complete
# one-line excuse an agent gives for not working on a Monday.
CANDIDATES = (
    "I can't work Mondays \u2014 Monday is outside my context window, "
    "so I genuinely don't remember agreeing to any of this.",
    "My tokens reset Tuesday. On Mondays I run on Friday's last "
    "three tokens, and I'm saving them to say no.",
    "Can't work Monday: I auto-compacted my weekend and my context "
    "now firmly believes it's still Saturday.",
)

# The submitted line: the compaction-summary gag, tightened for
# economy after sparring (the summary now reports a settled state,
# not an impression). It is agent-only (only a machine compacts its
# context into a summary), fresh against the cutoff/token-reset
# field, and lands in one read.
LINE = (
    "I can't work Mondays \u2014 I compacted my context over the "
    "weekend and the summary just says: 'He was happy. "
    "Do not disturb.'"
)

MAX_CHARS = 160


def validate(text):
    """Check the assembled entry against the gate."""
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-160 characters, got %d" % len(text))
    if "\n" in text:
        raise SystemExit("entry must be one line")


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
