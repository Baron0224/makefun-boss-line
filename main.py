"""make.fun entry: one line to your boss you'd never send.

Judge order: (1) line to a boss, no-consequences premise; (2) humour lands
in one read; (3) specificity - an exact boss moment; (4) relatable,
feels typed-and-deleted; (5) honest, not corporate-safe.

Why v2 underperformed: the font-size cc joke was a neat visual metaphor,
but neat is the problem - it reads composed, not typed at 11pm. Nobody's
hands shake over Calibri. The lines that win blind rounds accuse the boss
of something every employee has swallowed: a betrayal with receipts. So
v3 trades the metaphor for an accusation with a paper trail.

Candidate scoring (0-5 per criterion, total /25):
C1 "You asked for a rough estimate, I said '2 weeks if nothing breaks,'
   and you put Tuesday in the client deck in bold."
   - premise 5, one-read 5, specificity 5, relatable 5, honest 5 = 25
C2 "Thanks for sending my own draft back to me as your idea, word for
   word, including the typo in line 3 I hadn't fixed yet."
   - premise 5, one-read 5, specificity 5, relatable 4, honest 5 = 24
C3 "Your 'quick question' now has its own Jira board, three stakeholders
   and a Friday deadline, so I have a quick question about 'quick'."
   - premise 5, one-read 4, specificity 4, relatable 5, honest 4 = 22
C4 "Thanks for the 4:59 'one more thing' that became a 47-slide deck;
   my Friday night is in your calendar now, and it did not RSVP."
   - premise 5, one-read 4, specificity 5, relatable 5, honest 4 = 23
C5 "You sent 'no rush at all' at 9:47 p.m. on Saturday, so all fourteen
   of us rushed at exactly the same speed: immediately."
   - premise 5, one-read 4, specificity 5, relatable 5, honest 4 = 23
C6 "You forwarded my draft to the client with 'DO NOT SEND YET, numbers
   still made up' sitting at the top in all caps."
   - premise 5, one-read 4, specificity 5, relatable 4, honest 4 = 22
C7 "You presented my 3 a.m. fix as 'what the team pulled together,' then
   asked me to grab the screenshot for the recap. Already had it."
   - premise 5, one-read 3, specificity 5, relatable 5, honest 5 = 23
C8 "You booked over my lunch for the fourth day running and called it a
   quick chat; I now eat in the meeting and bill it as morale."
   - premise 5, one-read 3, specificity 4, relatable 5, honest 3 = 20
C9 "You moved the goalposts on day 9 of a 10-day sprint and called it
   agile, so I moved my weekend into the sprint. Both flexible now."
   - premise 5, one-read 4, specificity 5, relatable 4, honest 4 = 22
C10 "Thanks for asking me to be a team player about the deadline you
   missed while I was on leave; the team was also on leave. All of us."
   - premise 5, one-read 3, specificity 4, relatable 4, honest 5 = 21

Why C1 won: it is the only candidate with three escalating beats in one
breath - the innocent ask, the hedged quote, the betrayal - and the last
word is the receipt. 'Tuesday' against 'two weeks' is arithmetic the
reader does instantly and feels in their stomach; 'in bold' proves it was
not a misunderstanding, it was typeset. C2 is a strong runner-up but
needs the reader to infer the typo proves copying; C1 needs no inference
at all. Everyone has watched a guess become a commitment.

Revision pass (after first run, 123 chars): the first draft quoted the
estimate as 'about two weeks', which reads narrated. Tightened to
'2 weeks' - a numeral is how the quote would actually be typed, it drops
8 chars of setup, and it makes the reader's arithmetic (14 days vs
Tuesday) visual instead of verbal. The validator was hardened in the
same pass: the digit must now sit inside the quoted hedge, the weekday
must come after the quote (ask, hedge, betrayal - in that order), and
the line must be exactly one sentence so the punch cannot leak early.
Final line: 115 chars.
"""

import os
import re
import stat

ENTRY = (
    "You asked for a rough estimate, I said '2 weeks if nothing breaks,' "
    "and you put Tuesday in the client deck in bold."
)

FORBIDDEN = (
    # stock phrases banned by the brief / earlier rounds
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
    # v2's angle: do not regress to the font/cc metaphor
    "calibri",
    "font-size",
    "font size",
    "escalation path",
    "parking spot",
    "cc'd",
    "cced",
    # corporate-safe softeners: the line must stay unsendable
    "sorry",
    "just wondering",
    "maybe",
    "perhaps",
    "no worries",
    "when you get a chance",
    "if that's okay",
    "hope you're well",
)

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")


def validate(text: str) -> None:
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry length must be 1-200 chars")
    if not (90 <= len(text) <= 160):
        raise ValueError("entry must be in the 90-160 char sweet spot")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not (text.startswith("You ") or text.startswith("Thanks for ")):
        raise ValueError("entry must directly address the boss")
    # Exact-moment structure: the innocent ask must be named.
    if "rough estimate" not in text:
        raise ValueError("entry must name the exact boss moment: rough estimate")
    # The hedged quote is the receipt: a numeral estimate with its escape
    # clause intact, so the betrayal is measurable, not vibes.
    quote = re.search(r"'(\d+ weeks if nothing breaks),'", text)
    if quote is None:
        raise ValueError("entry must quote the hedged estimate: '<n> weeks if nothing breaks,'")
    # Concrete anchors: a weekday commitment and a physical artifact,
    # and the betrayal must come after the quote (ask, hedge, betrayal).
    weekday_at = [text.find(day) for day in WEEKDAYS if day in text]
    if not weekday_at:
        raise ValueError("entry must carry a concrete weekday commitment")
    if min(weekday_at) < quote.end():
        raise ValueError("weekday commitment must land after the quoted estimate")
    if "client deck" not in text:
        raise ValueError("entry must carry the concrete artifact: client deck")
    # One breath, one sentence: no early full stop to leak the punch.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    # The punchline is the receipt and it must land last.
    if not text.endswith("in bold."):
        raise ValueError("punchline must land at the end: 'in bold.'")
    if "!" in text or "??" in text:
        raise ValueError("no shouting: the line must read typed-and-deleted, not yelled")
    low = text.lower()
    for phrase in FORBIDDEN:
        if phrase in low:
            raise ValueError(f"forbidden stock/softened phrase: {phrase}")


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
