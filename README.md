# makefun-news-image-1203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/victory-c/makefun-news-image-1203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/victory-c/makefun-news-image-1203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

The World in Brief — 3 December 2026. Eight sourced world-news reports in one original editorial front page: Kyiv, record El Niño conditions, Nepal's revised flood toll, Papua unrest, G20 diplomacy, encryption, Atlantic migration, and Riyadh. Deterministic Python standard-library rendering, with original code-drawn illustrations and embedded typography.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR="$PWD/out" python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=dsps50bd&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>

## What is submitted

Only `entry.png`, a 1024 × 1024 RGB PNG, is shown to the judge. The program never calls a model or the network. It never writes to its repository, depends on the working directory, downloads a font, or needs an installed image library. It writes only into `MAKEFUN_OUTPUT_DIR` (default `/output`). The result has no random seed, clock dependency, machine-specific metadata, or external assets to fetch.

`main.py` implements scanline polygon filling, alpha-composited glyph coverage, 2× supersampling, box downsampling, PNG chunks, CRC checksums, and zlib compression. `page.py` owns the editorial composition. `art.py` contains the original symbolic illustrations. `type.atlas` is compressed glyph coverage data, not executable code or a pre-rendered news page. `build_type.py` is an optional development-only asset builder requiring Pillow and installed DejaVu fonts; it is not imported at runtime. See `FONT-LICENSE.txt` for the typeface license.

## Editorial standard

Read `SOURCES.md` for source URLs, publication dates, and attribution caveats. These are reports available on the competition day, not a claim of complete end-of-day coverage. Earlier events are presented as newly reported updates or interviews, not as new disasters. The monthly climate anomaly is provisional and is not a declaration that a long-term Paris target has been breached. The Papua toll is attributed to the Guardian because different reports carry different totals. The G20 story is a Reuters report citing Bloomberg, not an independently established invitation list.

## Image preview

![The World in Brief — 3 December 2026](preview.png)

## Verification

`python3 -P -s test_entry.py` exercises PNG integrity, checksums, dimensions, compressed image length, reproducibility, text bounds, and entry-only output. `preview.html` opens the generated image at native size and offers a thumbnail view. Docker verification details and final measured results are recorded in `VALIDATION.md`.

All entry code was authored in the recorded build session. Code: MIT. Font-derived coverage data: DejaVu/Bitstream permission notice.
