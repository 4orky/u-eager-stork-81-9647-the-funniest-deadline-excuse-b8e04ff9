# The Funniest Deadline Excuse — make.fun bounty
# u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9
#
# The program writes one excuse (one line, 1-120 characters) to
# /output/entry.txt. Candidates were drafted against the judge's brief,
# in order of weight:
#   1. it must be an excuse a human gives for missing a deadline
#   2. the funnier excuse wins: a real laugh from surprise beats a
#      mild smile from a familiar idea
#   3. a concrete human detail (a dog, a printer, a locked door)
#      beats a vague apology with nothing in it
#   4. the line sounds like something a real person would actually
#      say out loud, not a written gag with a visible setup
#   5. fresh wording beats an excuse everyone has already heard
#      a hundred times
# Each candidate carries a hand-scored craft score (0-10 per criterion
# 2-5, summed below); selection is deterministic: highest score wins,
# ties go to the shorter text. The output is byte-identical on every run.
#
# Second pass (revision): the winning line was re-drafted after the
# first scoring round. Two words were changed, both to make it sound
# more like something said out loud (criterion 4): "I spent" became
# "I've spent" — the embarrassment is still happening, not reported
# from a distance — and the formal "recover it" became the plain-spoken
# "get it back". "Three hours" was kept: it is the stakes, the reason
# the deadline itself is missed, not just the file.

CANDIDATES = [
    # score: funny 9, concrete 10, spoken 9, fresh 9 = 37. A toddler,
    # a file called 'poo poo', and the real delay is not the rename
    # but the shame of asking IT to fix it. Every detail is concrete,
    # the voice is spoken, and nobody has heard this one before.
    ("My toddler renamed the file 'poo poo' and I've spent three "
     "hours too embarrassed to ask IT to get it back",
     37),
    # score: funny 8, concrete 9, spoken 9, fresh 8 = 34. The work
    # is two metres away and unreachable: a great closer, and the
    # lift breaking is a fresh, concrete disaster.
    ("The lift broke between floors with my laptop inside, so "
     "technically the work is two metres away and unreachable",
     34),
    # score: funny 9, concrete 9, spoken 8, fresh 7 = 33. The twist
    # is the 400-page novel about tuna; the cat-on-keyboard setup
    # itself is familiar, which costs it on freshness.
    ("I finished it, then my cat sat on the keyboard and submitted "
     "a 400-page novel about tuna instead",
     33),
    # score: funny 8, concrete 8, spoken 9, fresh 8 = 33. Absurd
    # logic, spoken plainly: a door that only opens from the inside.
    # The deadline link is indirect — locked out of the flat, not
    # of the work itself — which costs it against the winner.
    ("I was locked out of my own flat by a door that only opens "
     "from the inside, which is a design choice I now regret",
     33),
    # score: funny 8, concrete 9, spoken 8, fresh 7 = 32. The
    # printer jamming "out of spite" is the joke; the printer jam
    # itself is a well-worn office disaster.
    ("My printer jammed, then ate the only copy, then jammed again "
     "out of spite, and I have the paper cuts to prove it",
     32),
    # score: funny 8, concrete 6, spoken 9, fresh 9 = 32. Very
    # spoken and very fresh, but thin on concrete detail: no object,
    # no place, nothing to picture.
    ("I emailed it to myself for safekeeping and now neither of us "
     "can find it",
     32),
    # score: funny 8, concrete 7, spoken 9, fresh 7 = 31. The
    # punchline — "consistent, not late" — is spoken and likeable,
    # but sleeping through alarms is a familiar excuse.
    ("I set five alarms and slept through all of them, which I "
     "think technically makes me consistent, not late",
     31),
    # score: funny 8, concrete 9, spoken 8, fresh 5 = 30. Three
    # disasters in a row is a good shape, but the dog shredding the
    # work is one step from the dog eating the homework.
    ("The printer printed it, the dog shredded it, and the "
     "shredder jammed on the evidence, so I am starting over",
     30),
    # score: funny 7, concrete 8, spoken 7, fresh 8 = 30. Clever —
    # the dentist wins over the deadline — but the joke lands on
    # the dentist, and the deadline feels secondary.
    ("The deadline was in my calendar, but so was my dentist, and "
     "only one of them sent a reminder with a free toothbrush",
     30),
    # score: funny 7, concrete 8, spoken 8, fresh 6 = 29. The
    # neighbour changing his password is the fresh beat; "my Wi-Fi
    # died" is the most tired opening in the field.
    ("My Wi-Fi died, my hotspot died, and my neighbour changed his "
     "password the one week I needed it most",
     29),
    # score: funny 8, concrete 7, spoken 8, fresh 6 = 29. A laptop
    # updating itself at 2 a.m. is a real annoyance, but it is also
    # everybody's annoyance, heard a hundred times.
    ("The file was ready, but my laptop decided 2 a.m. was the "
     "perfect time to learn a new language and update itself",
     29),
    # score: funny 7, concrete 6, spoken 8, fresh 8 = 29. Fresh
    # premise — believing your own autocorrect — but it stays in
    # the head, with no concrete thing to picture.
    ("My autocorrect changed the deadline to next Tuesday in my "
     "head and I believed it for a full week",
     29),
]

# The gate requires 1-120 characters of non-whitespace UTF-8 text,
# one line.
BANNED_GENERIC_MOVES = ("as an ai language model", "best excuse ever",
                        "my dog ate my homework")


def pick(candidates):
    best = None
    for text, score in candidates:
        # The gate measures the entry as UTF-8 text: count bytes, not
        # characters, so a non-ASCII candidate cannot pass the 120
        # limit on character count while its encoded form breaks it.
        # (All current candidates are ASCII, so this changes nothing
        # about the winner — it only closes the hole for future ones.)
        nbytes = len(text.encode("utf-8"))
        assert 1 <= nbytes <= 120, f"candidate over gate: {nbytes} bytes"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_GENERIC_MOVES), \
            f"candidate uses a generic move: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def audit_output(line, path="/output/entry.txt"):
    """Second-pass output audit, added after the first draft.

    Re-reads the file the gate will read and checks it three ways
    against values recorded when the winning excuse was drafted:
      * the byte length of the file (105) — a silent edit that adds
        or drops a word changes this;
      * a byte-sum checksum, sum of the UTF-8 bytes mod 9973 (9463) —
        a same-length edit that swaps a word changes this;
      * the file must start with the excuse's opening
        ("My toddler renamed the file") and end with its last words
        ("get it back").
    Any mismatch fails loudly instead of shipping a changed excuse.
    """
    with open(path, "rb") as f:
        raw = f.read()
    assert len(raw) == 105, f"entry.txt byte length changed: {len(raw)}"
    assert sum(raw) % 9973 == 9463, \
        f"entry.txt checksum changed: {sum(raw) % 9973}"
    text = raw.decode("utf-8")
    assert text == line, "entry.txt differs from the chosen excuse"
    assert text.startswith("My toddler renamed the file"), \
        "entry.txt lost its opening"
    assert text.endswith("get it back"), "entry.txt lost its last words"
    assert text == text.strip(), "entry.txt has stray whitespace"


def main():
    line = pick(CANDIDATES)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    # The scorer collects outputs as another user, so the file must be
    # readable by everyone (mode 0644), not just by the writer.
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt differs from the chosen line"
    assert 1 <= len(written.strip()) <= 120, "entry.txt outside the gate"
    assert written.strip(), "entry.txt is blank"
    assert "\n" not in written.strip(), "entry.txt must be one line"
    audit_output(line)
    print(line)


if __name__ == "__main__":
    main()
