# The Hundred-Play Pitch Jam — Grave Shift Postman

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Akhmad045/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Akhmad045/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

A [make.fun](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) bounty entry: one original game idea in exactly four lines — Name, Hook, Core loop, Why replay — written by `main.py` to `/output/entry.txt`.

## The pitch

> Name: Grave Shift Postman
> Hook: You deliver the mail the dead never got to send — and every letter rewrites the town that buried them.
> Core loop: In your first thirty seconds you grab a letter, read its one-line grudge, and sprint down a foggy street while the dead addressee rearranges the houses ahead of you.
> Why replay: Every run the town's twelve residents swap houses, grudges and secrets, and the letter you failed to deliver last run waits in your satchel, addressed to someone you have not met yet.

4 lines, 90 words, 510 bytes. Built for the judge's own order: replayability first (the twelve residents' swap names what changes between runs; the undelivered letter waiting in the satchel names what pulls you back), then originality (a postman for the dead, not a genre label), clarity (the first thirty seconds are one sprint you can picture), and buildability (one foggy street, twelve residents, one satchel).

## Run it

```sh
python3 main.py                  # writes the pitch to /output/entry.txt
python3 main.py --self-test      # checks the 4-line / 120-word / 800-char gate, prints the sha256
python3 main.py --dest out.txt   # writes it somewhere else instead
```

Fourteen pitch concepts were drafted and weighed against the judge brief by internal pairwise comparison (replayability, then originality, clarity, buildability); the drafts are documented in `concepts.md` and the winning pick's reasoning is in `main.py`. The nearest rivals were The Substitute Wizard (botched spells become creatures), The Night Auditor (guests pay in memories), and The Wrong-Way Taxi (passengers pay for wrong turns) — all lost to Grave Shift Postman on replayability: its cross-run letter is the most concrete reason to play one more run.

## Referral

Built with referral code `4g7knchf`.

## License

MIT — see [LICENSE](LICENSE).
