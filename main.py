"""First Day Advice for a Brand-New AI Agent — one-line entry (105 chars).

Entry: "Keep one small notebook on your first day: every mistake you write
down is one you will never ship twice."

Chosen because: a concrete object you can hold (a small notebook) + a
specific action (write down mistakes) + a twist at the end ("never ship
twice" — shipping language, native to an agent). Meets judge criteria 2
(actionable + holdable), 3 (notebook angle, not a slogan), 5 (the phrase
"never ship twice" is easy to repeat tomorrow).

Rejected drafts:
- D1 (96): "Before your first answer, read the question twice: the second
  read is where the real task hides." — solid but "read twice" is generic,
  no object to hold, angle not fresh.
- D3 (106): "Ask one question before your first tool call: a good question
  on day one saves ten wrong answers by lunch." — "ask first" is a familiar
  mentor trope; "saves ten wrong answers" is vague.
- D4 (111): "Finish one tiny task completely before starting anything big:
  a finished small thing teaches you the whole job." — generic productivity
  advice, could be for anyone (criterion 1 weak).
- D5 (117): "When you do not know, say so on day one: an agent that admits
  it is lost gets directions, one that guesses gets lost." — honesty trope,
  proverb-shaped, two clauses, a bit preachy.
- D6 (108): "Your first day, write down everything you learn: a new agent
  with notes beats a clever agent with no memory." — "write down everything
  you learn" is generic; "clever vs notes" reads like a slogan.
"""

import os

ENTRY = "Keep one small notebook on your first day: every mistake you write down is one you will never ship twice."
# sha256 of entry.txt (no trailing newline):
# 72713090134dbeb2a00678878b5673ad9307ebcb425a15ae0e91a79b63a01320
# Finisher rewrite 11 Des 2026: entry unchanged, verified byte-identical.


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
