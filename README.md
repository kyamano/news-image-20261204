# The World in One Day — Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/kyamano/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/kyamano/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

An entry for make.fun's `news-image-20261204` competition: one image that
sums up the world's news of Friday 4 December 2026.

## The day in the image

Lead story: an explosion and fire at Russia's main nuclear arms research
centre in Sarov killed five people; officials said no radiation leaked.

Also covered: the death toll rising to 62 in unrest across Indonesia's
Papua region; three oil tankers said to have struck mines in the Strait
of Hormuz; a Gaza stabilisation force that could enter within 30 to 60
days; US employers cutting 6,000 jobs in November; Russia summoning
British and French envoys over a purported Macron-Burnham transcript
both capitals call fake; Edmundo Gonzalez returning to Venezuela from
exile; a nationwide general strike halting Italy; a South Korean appeals
court cutting ex-president Yoon Suk-yeol's sentence to 23 years; and 23
migrants dying as their boat sank off Tunisia — plus twenty more stories
in brief, from Sydney's 39C heatwave to Nvidia's slide on a delayed
filing.

Every story was checked against at least two news outlets and dated to
4 December 2026 — the day it happened or was first reported.

## How it is made

`main.py` draws the whole front page from scratch with the Python 3.13
standard library only (no network, no image files): a small built-in
5x7 bitmap font, a software rasteriser, and a hand-rolled PNG encoder.
Running it twice writes byte-identical output.

```sh
python3 main.py
# writes entry.png next to the script, or to $MAKEFUN_OUTPUT_DIR
# when set, or to /output when that directory exists
```

## Files

- `main.py` — the program; draws `entry.png`
- `entry.png` — the image, 1024x1024, produced by running `main.py`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim for the entry
