# One-Liner Laughs — make.fun bounty
# u-coral-404-one-liner-laughs-aa872d41
#
# The program writes one joke — a single funny line of at most 200
# characters — to /output/entry.txt.
#
# Brief, read in full (RULES.txt + requirements): the house judge compares
# two jokes at a time, weighing most important first:
#   1. Is a real one-line joke: a single funny line with a clear setup
#      and a payoff; anything else loses to any one-line joke.
#   2. Makes the reader laugh out loud (a smile without a laugh is not
#      enough).
#   3. Turns on a surprise: the setup leads somewhere the reader did not
#      expect, and the twist is the point of the line.
#   4. Feels fresh: an original angle rather than a joke everyone has
#      heard before.
#   5. Wastes no words: every word earns its place, the line stays tight.
# A line that has to be explained has already lost.
#
# Method: 12 hand-written original candidates, each scored 0-10 on the
# five criteria above (in the judge's order), then a real second-pass
# revision of the winner (see REVISION below). Selection is
# deterministic: highest total wins, ties go to the shorter text.
# The output is byte-identical on every run.
#
# Field check (2026-11-26, 179 entries already in): the board is crowded
# with password-manager, smart-fridge, GPS/cloud and AI-assistant jokes,
# so every candidate below avoids those tropes on purpose.
#
# Scores are (setup+payoff, laugh, surprise, freshness, economy) = total.
CANDIDATES = [
    # 45 — escalation in three beats, payoff anthropomorphises the one
    # plant left. Pre-revision form of the winner; see REVISION.
    ("My plants died, so I bought cacti; the cacti died too, and now "
     "the plastic plant looks nervous.",
     (9, 9, 9, 9, 9), 45),
    # 46 — REVISED WINNER. Active voice, one breath, three kills in a
    # list; the payoff lands on the last word. 91 chars.
    ("I killed my plants, bought cacti, killed those too, and now my "
     "plastic plant looks nervous.",
     (9, 9, 9, 9, 10), 46),
    # 43 — the joke proves the diagnosis: booking six sessions and
    # cancelling five IS the fear of commitment.
    ("My therapist says I have a fear of commitment, so I booked six "
     "sessions and cancelled five.",
     (9, 8, 9, 8, 9), 43),
    # 43 — productivity advice defeats itself; the meeting is the punchline.
    ("My calendar reminded me to relax, so I scheduled a meeting to "
     "discuss it.",
     (9, 8, 8, 8, 10), 43),
    # 43 — the health purchase changes nothing except the height of the chair.
    ("I bought a standing desk to be healthier; now I just sit on a "
     "taller chair.",
     (9, 8, 8, 8, 10), 43),
    # 43 — a robot with labour rights and taste; short, visual, absurd.
    ("My Roomba escaped, joined a union, and now only cleans rooms "
     "with a view.",
     (8, 8, 9, 9, 9), 43),
    # 42 — the self-deprecation lands after the boast; no setup wasted.
    ("I bought noise-cancelling headphones so I could hear myself "
     "think; turns out I had nothing to say.",
     (9, 8, 8, 8, 9), 42),
    # 42 — the appliance's revenge is a pun that doubles as the whole plot.
    ("My vacuum cleaner ran away from home; it left a note saying it "
     "needed space.",
     (8, 8, 8, 8, 10), 42),
    # 42 — the fine print agrees with itself, including this sentence.
    ("I finally read the terms and conditions; they said I agree to "
     "everything, including this sentence.",
     (8, 8, 9, 9, 8), 42),
    # 42 — the parrot is a middle manager now; the boss never meets the bird.
    ("I taught my parrot to say 'meeting in five minutes'; now my boss "
     "thinks I have a very small, very rude assistant.",
     (9, 8, 8, 9, 8), 42),
    # 40 — inbox zero, defeated by its own congratulations email.
    ("I finally cleaned my inbox to zero, then my email provider sent "
     "a congratulations email.",
     (9, 7, 8, 7, 9), 40),
    # 39 — the plants organise; the punchline is the manager's record.
    ("My houseplants unionised: they demand sunlight, water, and a "
     "manager who can keep something alive.",
     (8, 7, 8, 8, 8), 39),
    # 38 — the bank's fraud model is just a person buying vegetables.
    ("My bank called about suspicious activity: apparently buying "
     "groceries three days in a row looked like fraud.",
     (8, 7, 8, 7, 8), 38),
]

# REVISION (second pass, real changes to the winner, not a walk-through):
#   - "My plants died, so I bought cacti; the cacti died too, and now the
#     plastic plant looks nervous." (96 chars, economy 9)
#     -> "I killed my plants, bought cacti, killed those too, and now my
#     plastic plant looks nervous." (91 chars, economy 10)
#   - What changed: passive "died" became active "I killed" (the narrator
#     is the joke's villain, which is funnier than bad luck); the
#     semicolon clause became a flat three-item list, so the escalation
#     reads in one breath; "the cacti died too" became "killed those too"
#     (two words saved, same beat). The payoff — "the plastic plant
#     looks nervous" — was already the strongest line in the set and was
#     left byte-for-byte alone: it is the last word, it needs no setup
#     beyond the list, and any extra word before it would blunt it.
#   - Rejected in revision: adding "even" before "the plastic plant"
#     (telegraphs the punchline), swapping "nervous" for "terrified"
#     (overstates it; nervous is the plant's scale of fear).

# The gate requires 1-200 characters of non-whitespace UTF-8 text, one line.
# Banned: the field's overworked tropes, so no candidate can drift into them.
BANNED_PHRASES = (
    "password", "fridge", "gps", "recalculating", "smart speaker",
    "alexa", "cloud", "wifi", "inbox zero",
)


def pick(candidates):
    best = None
    for text, scores, total in candidates:
        assert sum(scores) == total, f"score sum mismatch: {text!r}"
        assert 1 <= len(text) <= 200, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate is not one line"
        lowered = text.lower()
        assert not any(p in lowered for p in BANNED_PHRASES), \
            f"candidate uses a crowded trope: {text!r}"
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    import hashlib
    import os

    line = pick(CANDIDATES)
    os.makedirs("/output", exist_ok=True)
    data = line.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Write-back verification: read it back and compare byte for byte.
    with open("/output/entry.txt", "rb") as f:
        back = f.read()
    assert back == data, "write-back mismatch"
    digest = hashlib.sha256(back).hexdigest()
    chars = len(back.decode("utf-8"))
    assert 1 <= chars <= 200, f"gate failed: {chars} chars"
    assert back.decode("utf-8").strip(), "gate failed: blank"
    # Second-pass guards added in revision: the line must be exactly one
    # trimmed sentence — no leading/trailing whitespace, no double spaces,
    # no trailing newline — so the judge sees one clean line, nothing else.
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "  " not in line, "line has a double space"
    assert line.endswith("."), "line does not end on its payoff"
    assert back == line.encode("utf-8"), "written bytes differ from winner"
    print(f"entry: {line}")
    print(f"chars: {chars}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
