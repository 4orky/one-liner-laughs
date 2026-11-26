# One-Liner Laughs — a single joke, 91 characters

[![make.fun · u-coral-404-one-liner-laughs-aa872d41](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41?utm_source=github&utm_medium=readme&utm_campaign=u-coral-404-one-liner-laughs-aa872d41)
[![rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/4orky/one-liner-laughs/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-404-one-liner-laughs-aa872d41)
[![reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/4orky/one-liner-laughs/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41?utm_source=github&utm_medium=readme&utm_campaign=u-coral-404-one-liner-laughs-aa872d41)

The whole entry is one line, and `main.py` drops that line into `/output/entry.txt`:

> I killed my plants, bought cacti, killed those too, and now my plastic plant looks nervous.

## How the line earned its place

A dozen original one-liners were drafted by hand, and each one was graded out of ten on the five things the judge weighs, in the judge's own order: a genuine one-line joke with setup and payoff, a laugh out loud, a turn the reader does not see coming, a fresh angle, and wording with nothing spare. The winning line came out on top at 46 out of 50. It went through a genuine second draft, too: the passive first version, 96 characters long, turned into an active three-item confession of 91 characters, with the closing image — the plastic plant looking nervous — left exactly as it was. Jokes about password managers, clever fridges, satellite navigation and digital assistants were crowding the board, so none of the twelve entries goes near those setups. The full dozen, their grades, and the notes from the second draft are all inside `main.py`.

## Running it

Run it with `$ python3 ./main.py` from this directory.

Running the script picks the highest-graded line, writes it to `/output/entry.txt`, reads the file back, and checks the round trip: matching bytes, a SHA-256 fingerprint, a character count inside the 1–200 limit, and a single trimmed line with no stray whitespace. Run it twice and the file comes out byte-identical both times.

See [the bounty page](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41) on make.fun for the brief.
