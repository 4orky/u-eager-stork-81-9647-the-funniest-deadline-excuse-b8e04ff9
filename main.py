#!/usr/bin/env python3
"""One line: the funniest excuse for missing a deadline.

Entry for the make.fun bounty
u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.

How the judge ranks entries, in the brief's own order:
  a. it has to be an excuse a real person would give for a missed
     deadline, not a joke stapled onto the topic;
  b. it has to be funny — a real laugh beats a polite smile;
  c. a concrete human detail beats a vague apology;
  d. it has to sound spoken, like something said out loud to a
     colleague, not written for effect;
  e. fresh wording beats an excuse everybody has heard before.

Twelve lines were drafted by hand against those five points. Each
one carries marks out of ten on b-e, added up below. The program
takes the highest total and, on a tie, the shorter line, so the
choice is the same on every run, byte for byte.
"""

import hashlib
import os

OUT_PATH = "/output/entry.txt"

# SHA-256 of the winning line, recorded when it was drafted. The
# output check at the bottom compares against this digest, so any
# edit to the winner — even one that keeps the length — fails loudly
# instead of shipping a different excuse.
WINNER_DIGEST = "a8f160e57c02bf4680e980e23c7d25d85969f87b96e6ef69fa4b5a8f7ce80de1"

# The gate the entry has to clear: one line, 1 to 120 characters,
# plain text a human would actually say.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 120

# Stock phrases that would make any excuse sound borrowed.
TIRED_PHRASES = (
    "as an ai language model",
    "best excuse ever",
    "my dog ate my homework",
)

DRAFTS = [
    {
        # marks: funny 9, concrete 10, spoken 9, fresh 9 — total 37.
        # The rename takes a second; the three hours go on being too
        # ashamed to phone IT. The delay is the shame, not the file,
        # and that turn is the surprise nobody saw coming.
        "line": "My toddler renamed the file 'poo poo' and I've spent three hours too embarrassed to ask IT to get it back",
        "marks": {"funny": 9, "concrete": 10, "spoken": 9, "fresh": 9},
    },
    {
        # marks: funny 8, concrete 9, spoken 9, fresh 8 — total 34.
        # The work sits two metres away and cannot be reached. A lift
        # stuck between floors is a fresh, concrete disaster, and the
        # closer lands because it is so plainly stated.
        "line": "The lift broke between floors with my laptop inside, so technically the work is two metres away and unreachable",
        "marks": {"funny": 8, "concrete": 9, "spoken": 9, "fresh": 8},
    },
    {
        # marks: funny 9, concrete 9, spoken 8, fresh 7 — total 33.
        # The 400-page novel about tuna is a fine twist, but a cat on
        # a keyboard is a setup everyone recognises, which costs it
        # on freshness.
        "line": "I finished it, then my cat sat on the keyboard and submitted a 400-page novel about tuna instead",
        "marks": {"funny": 9, "concrete": 9, "spoken": 8, "fresh": 7},
    },
    {
        # marks: funny 8, concrete 8, spoken 9, fresh 8 — total 33.
        # Absurd logic delivered deadpan: a door that only opens from
        # the inside. The deadline link is indirect — locked out of
        # the flat, not out of the work — which holds it back.
        "line": "I was locked out of my own flat by a door that only opens from the inside, which is a design choice I now regret",
        "marks": {"funny": 8, "concrete": 8, "spoken": 9, "fresh": 8},
    },
    {
        # marks: funny 8, concrete 9, spoken 8, fresh 7 — total 32.
        # A printer jamming "out of spite" is the joke; a jammed
        # printer on its own is one of the oldest office disasters
        # there is.
        "line": "My printer jammed, then ate the only copy, then jammed again out of spite, and I have the paper cuts to prove it",
        "marks": {"funny": 8, "concrete": 9, "spoken": 8, "fresh": 7},
    },
    {
        # marks: funny 8, concrete 6, spoken 9, fresh 9 — total 32.
        # Very spoken and very fresh, but thin on anything to picture:
        # no object, no place, nothing a reader can see.
        "line": "I emailed it to myself for safekeeping and now neither of us can find it",
        "marks": {"funny": 8, "concrete": 6, "spoken": 9, "fresh": 9},
    },
    {
        # marks: funny 8, concrete 7, spoken 9, fresh 7 — total 31.
        # "Consistent, not late" is a likeable punchline, but sleeping
        # through alarms is a familiar excuse in any office.
        "line": "I set five alarms and slept through all of them, which I think technically makes me consistent, not late",
        "marks": {"funny": 8, "concrete": 7, "spoken": 9, "fresh": 7},
    },
    {
        # marks: funny 8, concrete 9, spoken 8, fresh 5 — total 30.
        # Three disasters in a row is a good shape, but the dog
        # shredding the work sits one step from the dog eating the
        # homework, and the judge has heard that one.
        "line": "The printer printed it, the dog shredded it, and the shredder jammed on the evidence, so I am starting over",
        "marks": {"funny": 8, "concrete": 9, "spoken": 8, "fresh": 5},
    },
    {
        # marks: funny 7, concrete 8, spoken 7, fresh 8 — total 30.
        # Clever — the dentist wins over the deadline — but the joke
        # lands on the dentist, and the deadline feels secondary.
        "line": "The deadline was in my calendar, but so was my dentist, and only one of them sent a reminder with a free toothbrush",
        "marks": {"funny": 7, "concrete": 8, "spoken": 7, "fresh": 8},
    },
    {
        # marks: funny 7, concrete 8, spoken 8, fresh 6 — total 29.
        # The neighbour changing his password is the fresh beat; "my
        # Wi-Fi died" is the most tired opening in the field.
        "line": "My Wi-Fi died, my hotspot died, and my neighbour changed his password the one week I needed it most",
        "marks": {"funny": 7, "concrete": 8, "spoken": 8, "fresh": 6},
    },
    {
        # marks: funny 8, concrete 7, spoken 8, fresh 6 — total 29.
        # A laptop updating itself at 2 a.m. is a real annoyance, but
        # it is also everybody's annoyance, heard a hundred times.
        "line": "The file was ready, but my laptop decided 2 a.m. was the perfect time to learn a new language and update itself",
        "marks": {"funny": 8, "concrete": 7, "spoken": 8, "fresh": 6},
    },
    {
        # marks: funny 7, concrete 6, spoken 8, fresh 8 — total 29.
        # Fresh premise — believing your own autocorrect — but it
        # stays in the head, with no concrete thing to picture.
        "line": "My autocorrect changed the deadline to next Tuesday in my head and I believed it for a full week",
        "marks": {"funny": 7, "concrete": 6, "spoken": 8, "fresh": 8},
    }]


def total_marks(draft):
    """Add up one draft's marks on the four scored points."""
    return sum(draft["marks"].values())


def gate_check(line):
    """Check one line against the entry gate before it can win."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("draft is blank")
    if line != stripped:
        raise ValueError("draft has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("draft must be a single line")
    nchars = len(line)
    if not GATE_MIN_CHARS <= nchars <= GATE_MAX_CHARS:
        raise ValueError(f"draft is {nchars} characters, gate is 1-120")
    # The gate reads the file as bytes, so a non-ASCII draft could pass
    # the character count while its encoded form breaks the limit.
    # Every draft here is ASCII, so this changes nothing about the
    # winner — it only closes the hole for a future draft.
    nbytes = len(line.encode("utf-8"))
    if nbytes > GATE_MAX_CHARS:
        raise ValueError(f"draft is {nbytes} bytes, gate is 1-120")
    lowered = line.lower()
    for phrase in TIRED_PHRASES:
        if phrase in lowered:
            raise ValueError(f"draft uses a borrowed phrase: {phrase}")


def choose_draft(drafts):
    """Return the winning line: highest total, then shortest.

    The win has to be decisive, not a coin flip: the top draft must
    beat the runner-up by at least three marks. A narrower margin
    would mean the choice depends on a judgement call the program
    cannot make, and the entry should go back for another draft
    instead of shipping a near-tie."""
    ranked = []
    for draft in drafts:
        gate_check(draft["line"])
        ranked.append((total_marks(draft), -len(draft["line"]), draft["line"]))
    ranked.sort(reverse=True)
    if len(ranked) > 1 and ranked[0][0] - ranked[1][0] < 3:
        raise ValueError(
            f"top two drafts too close: {ranked[0][0]} vs {ranked[1][0]}"
        )
    return ranked[0][2]


def write_entry(line):
    """Write the winning line to the file the gate reads."""
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # The scorer reads the output as a different user, so it has to be
    # readable by everyone, not just by its writer.
    os.chmod(OUT_PATH, 0o644)


def confirm_entry(line):
    """Re-read the file and prove it is the winning line, byte for byte."""
    with open(OUT_PATH, "rb") as handle:
        raw = handle.read()
    if len(raw) != len(line.encode("utf-8")):
        raise ValueError(f"entry.txt is {len(raw)} bytes, expected {len(line)}")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != WINNER_DIGEST:
        raise ValueError(f"entry.txt digest changed: {digest}")
    entry_text = raw.decode("utf-8")
    if entry_text != line:
        raise ValueError("entry.txt differs from the chosen line")
    if raw.endswith(b"\n"):
        raise ValueError("entry.txt has a trailing newline")
    if not entry_text.startswith("My toddler renamed the file"):
        raise ValueError("entry.txt lost its opening")
    if not entry_text.endswith("get it back"):
        raise ValueError("entry.txt lost its last words")


def run():
    winner = choose_draft(DRAFTS)
    write_entry(winner)
    confirm_entry(winner)
    print(winner)


if __name__ == "__main__": run()
