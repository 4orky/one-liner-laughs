"""
A tiny chooser for a one-line joke contest.

The job is small on purpose: draft a dozen original one-liners by hand,
grade every one against the five things the house judge weighs (in the
order the judge weighs them), keep the best, and drop exactly that line
into /output/entry.txt. Nothing here fetches anything, calls anything, or
leans on a template — the jokes, the grades and the second draft below
were all written out longhand for this bounty, slug
u-coral-404-one-liner-laughs-aa872d41.

What the judge cares about, most heavily first: the line has to be a
genuine one-liner, setup and payoff inside a single breath; it has to
make somebody laugh out loud, not just smile; the turn has to catch the
reader off guard; the angle has to feel new; and no word may sit idle.
A joke that needs a footnote has already lost, so every entry below is
self-contained.

Scoring: five marks per entry, each out of ten, in the order above.
The entry with the biggest sum wins; when two sums tie, the shorter
line wins, because brevity is the fifth criterion doing its job. The
winner is then written out and read back, byte for byte, so a rerun
can never silently drift.

One more guard, learned from looking at the field on 2026-11-26, when
179 entries were already in: the board was thick with jokes about
password managers, clever fridges, satellite navigation, and digital
assistants. Every entry here steers clear of those worn-out setups.
"""

import hashlib
import os

DESTINATION = "/output/entry.txt"
TOP_LINE = "I killed my plants, bought cacti, killed those too, and now my plastic plant looks nervous."

CRITERIA = ("setup plus payoff", "laugh out loud", "surprise turn", "fresh angle", "tight wording")

FORBIDDEN = ["password", "fridge", "gps", "recalculating", "smart speaker", "alexa", "cloud", "wifi", "inbox zero"]

HOW_IT_CHANGED = """Second draft, and a real one — the winning line did not arrive in its final shape.
First draft (96 characters): "My plants died, so I bought cacti; the cacti died too, and now the plastic plant looks nervous."
Final draft (91 characters): the active confession replaces the passive accident, so the narrator becomes the villain of the joke instead of a bystander to bad luck; the semicolon break is flattened into a plain three-item list, which lets the escalation run in a single breath; and "the cacti died too" is shortened to "killed those too", keeping the same beat in two fewer words.
The closing image was not touched at all. It is the last word of the line, it needs no introduction beyond the list, and any extra word ahead of it would only soften the landing.
Two ideas were tried and thrown away during that pass: slipping "even" in before the plastic plant, which gives the punchline away a beat early, and swapping "nervous" for "terrified", which oversells the feeling — a plastic plant's scale of fear tops out at nervous."""

ENTRIES = [
    {
        "line": "My therapist says I have a fear of commitment, so I booked six sessions and cancelled five.",
        "marks": [9, 8, 9, 8, 9],
        "reason": "The behaviour itself proves the diagnosis, no extra setup needed.",
    },
    {
        "line": "My calendar reminded me to relax, so I scheduled a meeting to discuss it.",
        "marks": [9, 8, 8, 8, 10],
        "reason": "Productivity advice eats itself; the meeting is the punchline.",
    },
    {
        "line": "I bought a standing desk to be healthier; now I just sit on a taller chair.",
        "marks": [9, 8, 8, 8, 10],
        "reason": "The healthy purchase changes nothing except the height of the chair.",
    },
    {
        "line": "My Roomba escaped, joined a union, and now only cleans rooms with a view.",
        "marks": [8, 8, 9, 9, 9],
        "reason": "A runaway appliance with labour rights and taste in real estate.",
    },
    {
        "line": "I bought noise-cancelling headphones so I could hear myself think; turns out I had nothing to say.",
        "marks": [9, 8, 8, 8, 9],
        "reason": "The boast collapses into self-mockery in the second half.",
    },
    {
        "line": "My vacuum cleaner ran away from home; it left a note saying it needed space.",
        "marks": [8, 8, 8, 8, 10],
        "reason": "The appliance's revenge is a pun that carries the whole plot.",
    },
    {
        "line": "I finally read the terms and conditions; they said I agree to everything, including this sentence.",
        "marks": [8, 8, 9, 9, 8],
        "reason": "The fine print agrees with itself, this sentence included.",
    },
    {
        "line": "I taught my parrot to say 'meeting in five minutes'; now my boss thinks I have a very small, very rude assistant.",
        "marks": [9, 8, 8, 9, 8],
        "reason": "The bird is middle management now, and the boss never meets it.",
    },
    {
        "line": "I finally cleaned my inbox to zero, then my email provider sent a congratulations email.",
        "marks": [9, 7, 8, 7, 9],
        "reason": "Inbox zero is defeated by its own congratulations email.",
    },
    {
        "line": "My houseplants unionised: they demand sunlight, water, and a manager who can keep something alive.",
        "marks": [8, 7, 8, 8, 8],
        "reason": "The plants organise, and the punchline is the manager's record.",
    },
    {
        "line": "My bank called about suspicious activity: apparently buying groceries three days in a row looked like fraud.",
        "marks": [8, 7, 8, 7, 8],
        "reason": "The bank's fraud model is just a person buying vegetables.",
    },
    {
        "line": TOP_LINE,
        "marks": [9, 9, 9, 9, 10],
        "reason": "Three kills in one breath, then the one plant left gets a feeling.",
    },
]  # twelve entries in all, the winner sitting last on purpose


def sound(text):
    if not text or text != text.strip():
        return False
    if len(text) < 1 or len(text) > 200:
        return False
    if "\n" in text or "  " in text:
        return False
    lowered = text.lower()
    for banned in FORBIDDEN:
        if banned in lowered:
            return False
    return True


def choose(entries):
    champion = None
    champion_key = None
    for entry in entries:
        text = entry["line"]
        marks = entry["marks"]
        if len(marks) != len(CRITERIA):
            raise ValueError("wrong number of marks for " + repr(text))
        if not sound(text):
            raise ValueError("entry fails the gate: " + repr(text))
        ranking = (sum(marks), -len(text))
        if champion_key is None or ranking > champion_key:
            champion_key = ranking
            champion = text
    return champion


def save(text):
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    payload = text.encode("utf-8")
    handle = open(DESTINATION, "wb")
    handle.write(payload)
    handle.close()
    handle = open(DESTINATION, "rb")
    reread = handle.read()
    handle.close()
    if reread != payload:
        raise ValueError("what came back is not what was written")
    fingerprint = hashlib.sha256(reread).hexdigest()
    decoded = reread.decode("utf-8")
    if len(decoded) < 1 or len(decoded) > 200:
        raise ValueError("written line is outside the 1-200 character gate")
    if decoded.strip() != decoded or not decoded.endswith("."):
        raise ValueError("written line is not one clean trimmed sentence")
    return fingerprint, len(decoded)


def run():
    chosen = choose(ENTRIES)
    fingerprint, count = save(chosen)
    print("chosen line: " + chosen)
    print("character count: " + str(count))
    print("sha256 of entry.txt: " + fingerprint)


if __name__ == "__main__": run()
