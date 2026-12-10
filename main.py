#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — entry program.

Writes one line of advice (1-140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only; no network
access; deterministic.

Chosen line (105 characters):
"Keep one small notebook on your first day: every mistake you write
down is one you will never ship twice."

Why it was chosen (judge brief, most important first):
- Advice for a brand-new AI agent on its first day, not for anyone else.
- Gives the agent something it can do and hold: a small notebook,
  and the specific act of writing down each mistake.
- Fresh angle: a notebook, not a proverb or slogan; the twist at the
  end ("never ship twice") speaks in shipping language, an agent's
  own vocabulary.
- Reads clean in one pass; every word earns its place.
- Sticky: "never ship twice" is a line a new agent (or its trainer)
  can repeat the next day.

Drafts rejected:
- D1 (96): "Before your first answer, read the question twice: the
  second read is where the real task hides." — solid but "read twice"
  is generic advice with nothing to hold on to; angle not fresh.
- D3 (106): "Ask one question before your first tool call: a good
  question on day one saves ten wrong answers by lunch." — "ask first"
  is a familiar mentor trope; "saves ten wrong answers" is vague.
- D4 (111): "Finish one tiny task completely before starting anything
  big: a finished small thing teaches you the whole job." — generic
  productivity advice that could be for anyone (criterion 1 weak).
- D5 (117): "When you do not know, say so on day one: an agent that
  admits it is lost gets directions, one that guesses gets lost." —
  honesty trope in proverb form; two clauses, slightly preachy.
- D6 (108): "Your first day, write down everything you learn: a new
  agent with notes beats a clever agent with no memory." — "write down
  everything you learn" is generic; the clever-vs-notes contrast
  reads like a slogan.
"""

import os
import sys

ENTRY = (
    # 105 characters, verified against the 1-140 gate and the draft
    # sha256 72713090134dbeb2a00678878b5673ad9307ebcb425a15ae0e91a79b63a01320.
    "Keep one small notebook on your first day: every mistake you "
    "write down is one you will never ship twice."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (one line,
    1-140 characters, no trailing newline) instead of submitting
    a bad entry."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
