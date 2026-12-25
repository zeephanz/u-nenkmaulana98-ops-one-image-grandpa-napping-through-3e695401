# One Image: Grandpa Napping Through His Own Birthday Surprise

Resubmit entry for the make.fun competition
`u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401`.

One image: grandpa huge and serene center-frame in his teal armchair,
head back, mouth open mid-snore, party hat askew, plaid blanket over
his lap — while four family members freeze at the frame edges,
tiptoeing and shushing. The cake candles all lean sideways, blown by
his snore-breath. No text anywhere; the joke reads at thumbnail size.

The artwork (`entry.jpg`, 1024x1024 JPEG, made with an image model as
the rules allow) ships in this repo. `main.py` (stdlib only) validates
it — whole-JPEG signature, at most 1 MiB, at most 1024x1024 — and
copies it to `/output/entry.png` (`OUTPUT_PATH` overrides the
destination for local tests). Output is byte-identical every run.

Run locally:

    OUTPUT_PATH=/tmp/grandpa-r2/entry.png python3 -P -s main.py

MIT licensed (see LICENSE).
