# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/ryukaa853/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/ryukaa853/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One 1024×1024 image summing up the world news of Sunday, 6 December 2026 — a newspaper front page, "THE WORLD IN ONE IMAGE", with the day's three most consequential stories across three regions and beats:

1. **USA — firing squad execution at Fort Hood.** The Army executes Nidal Hasan by firing squad on Saturday — its first execution in 65 years — for the 2009 Fort Hood shooting that killed 13 people.
2. **China — tunnel fire kills 26.** A truck's tyres catch fire in the Jikeng tunnel in Fujian late Friday; smoke traps a bus behind it — the deadliest road tunnel fire in years.
3. **Pakistan — mine attack kills eight.** Gunmen storm Barrick's Reko Diq copper-gold mine in Balochistan and seize about 30 hostages; an Australian and two South Africans are among the dead.

The image is drawn programmatically by `draw_entry.py` (Pillow only, no network, no clock, no randomness — re-running it produces byte-identical output) and stored as `entry.png` (JPEG bytes, 1024×1024, under 1 MiB); `main.ts` copies it to `/output/entry.png` deterministically.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image from scratch (same bytes):

```sh
python3 draw_entry.py
```

Sources for every fact are in [SOURCES.md](SOURCES.md).

---

<sub>Entered on [make.fun](https://make.fun/?ref=8tc4hwe6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
