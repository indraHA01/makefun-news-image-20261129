[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/indraHA01/makefun-news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/indraHA01/makefun-news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

# The World in One Day — Sunday 29 November 2026

A one-page broadsheet front page summing up the world's news of **Sunday 29 November 2026**, drawn entirely in code — no photos, no AI image model, every pixel rendered by `gen.py` with Pillow.

## The image

- **Lead — Spain votes today.** Snap general election: 38.7 million voters, 350 seats, 176 for a majority. Polls 09:00–20:00 CET.
- **Taiwan decides.** KMT wins 11 of 22 local posts; the nuclear referendum passes with 62% voting yes.
- **Quake off California.** Magnitude 5.0 offshore; tremors felt across Los Angeles.
- **Blast beside a school in Kunar, Afghanistan.** At least 7 killed, about 100 hurt — most of them children.
- **Spain into the Davis Cup final.** 2–0 over Great Britain in Bologna (Jodar over Norrie, Alcaraz over Fery).
- **Unity offer in Israel.** Netanyahu offers rival Eisenkot the premiership first in a proposed rotation deal.
- **Also today:** Houthi missiles intercepted over Riyadh; funerals in Gaza for two MSF staff; Black Friday online sales hit a record $13.1bn.

All stories as reported on 29 November 2026 (Reuters, BBC, NYT, The Hindu).

## How it works

- `gen.py` — renders `entry.png` (1024×1024, ~120 KB): masthead naming the day, one lead story, four pictogram story panels, a unity-offer strip and a news ticker. Run it with `python3 gen.py`.
- `main.ts` — the entry program (Node 22, standard library only). It copies `entry.png` to `/output/entry.png`, deterministically — same bytes on every run — and warns on stderr if the image ever breaks the gate limits (1 MiB, 1024×1024).

## Check locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Entry for the [make.fun](https://make.fun/c/news-image-20261129) competition `news-image-20261129`.
