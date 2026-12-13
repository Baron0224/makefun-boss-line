"""make.fun entry: one line to your boss you'd never send.

Judge order: (1) line to a boss, no-consequences premise; (2) humour lands
in one read; (3) specificity - an exact boss moment; (4) relatable,
feels typed-and-deleted; (5) honest, not corporate-safe.

Candidate scoring (0-5 per criterion, total /25):
C1 "Thanks for moving my 1:1 to 'Quick Sync - No Agenda' for the 9th week;
   I've started bringing my own agenda and a small folding chair."
   - premise 5, one-read 3, specificity 4, relatable 4, honest 3 = 19
C2 "That typo on slide 14 was in the deck you approved at 11:47 p.m.,
   so yes, I left 'synergie' in production."
   - premise 5, one-read 3, specificity 5, relatable 3, honest 4 = 20
C3 "You scheduled 'Optional: Team Fun' at 8:30 a.m. on Monday; nothing
   about that invite was optional and we both knew it by 8:31."
   - premise 5, one-read 4, specificity 5, relatable 5, honest 4 = 23
C4 "Thanks for asking me to 'just eyeball' the 212-row spreadsheet at
   5:58 p.m.; my eyeballs have filed a formal complaint."
   - premise 5, one-read 4, specificity 4, relatable 4, honest 3 = 20
C5 WINNER "You cc'd my manager's manager on a font-size question, so
   congratulations: Calibri 11 now has its own escalation path and a
   parking spot."
   - premise 5, one-read 5, specificity 5, relatable 5, honest 5 = 25
C6 "When you said 'let's circle back' for the 4th time, I drew an actual
   circle in my notebook and I've been living in it since March."
   - premise 5, one-read 4, specificity 3, relatable 4, honest 4 = 20
C7 "You renamed my file 'FINAL_v2' to 'FINAL_v2_USE_THIS' at midnight;
   the document was one sentence long and you edited the period."
   - premise 5, one-read 4, specificity 4, relatable 4, honest 4 = 21
   (also rejected: file-name angle sits too close to the brief's stock set)
C8 "You left my 'quick question' on read for 6 days, then answered a
   different question entirely, in a new thread, with no greeting."
   - premise 5, one-read 3, specificity 4, relatable 4, honest 4 = 20

Why C5 won: the exact moment (a cc to the skip-level over font size) is
fresh, the concrete artifact (Calibri 11) makes it instantly visual, and
the escalation-path payoff reads typed-and-deleted rather than bitter.
Revision pass: first draft ended at "escalation path"; adding "and a
parking spot" gives a second, smaller laugh without extra setup. 137 chars.
"""

import os
import re
import stat

ENTRY = (
    "You cc'd my manager's manager on a font-size question, so "
    "congratulations: Calibri 11 now has its own escalation path and a parking spot."
)

FORBIDDEN = (
    "per my last email",
    "final_v7",
    "2am ping",
    "2 a.m. ping",
    "nephew",
    "feedback sandwich",
    "my boss is annoying",
    "micromanager",
    "meeting that could have been an email",
    "meeting that could be an email",
    "circle back",
    "quick sync",
    "touch base",
    "synergy",
)


def validate(text: str) -> None:
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry length must be 1-200 chars")
    if not (110 <= len(text) <= 170):
        raise ValueError("entry must be in the 110-170 char sweet spot")
    if not (text.startswith("You ") or text.startswith("Thanks for ")):
        raise ValueError("entry must directly address the boss")
    if not re.search(r"\d", text):
        raise ValueError("entry must carry a concrete number, not just a quoted phrase")
    if "!" in text or "??" in text:
        raise ValueError("no shouting: the line must read typed-and-deleted, not yelled")
    low = text.lower()
    for phrase in FORBIDDEN:
        if phrase in low:
            raise ValueError(f"forbidden stock phrase: {phrase}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    expected = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("read-back mismatch")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit(f"unexpected mode {oct(mode)}")


if __name__ == "__main__":
    main()
