[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Rebirth-10086/news-image-20261204-makefun/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Rebirth-10086/news-image-20261204-makefun/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Image — 4 December 2026

A magazine-cover editorial poster that sums up the world news of Friday
4 December 2026 in a single image. Four illustrated panels in a unified
screen-print style — ink navy, cream, and burnt orange — each carry one of
the day's defining stories under a short headline, beneath a dated masthead.

The four panels:

- **KYIV MOURNS** — overnight strikes on energy infrastructure leave six regions without power.
- **A WAR THAT COULD SPREAD** — Rubio's closed-door warning and a fabricated Kremlin call transcript widen the rift.
- **THE CHIPS THAT SLIPPED AWAY** — contradictions in testimony by Jensen Huang's lawyers over chip exports.
- **BITCOIN CRASHES** — bitcoin falls about 15% in two days toward $50,000 as the NSA and tech firms warn AI threatens crypto.

## Files

- `main.ts` — validates `entry.png` against the competition gate and copies it to the output directory.
- `generate_image.py` — exports the 1024×1024 competition file from `artwork_master.png`.
- `artwork_master.png` — the full-size artwork (1600×1600).
- `entry.png` — the competition image (JPEG bytes under the required name).
- `SOURCES.md` — the news sources behind each panel.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output node main.ts
```

`main.ts` checks the image's size, format, and dimensions before copying it,
and prints a one-line summary of what was written. If `MAKEFUN_OUTPUT_DIR`
is not set, the output directory defaults to `/output`.

To regenerate `entry.png` from the artwork master (requires Python 3 with
Pillow):

```sh
python3 generate_image.py
```
