# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b244-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b244-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image that sums up the world's news of **Thursday 26 November 2026**,
drawn as a newspaper front page: a giant serif date title, a strip of six
big numbers, a region bar with story counts, a "THE DAY IN UTC" strip,
three equal hero columns, ten illustrated cards, a dotted world map with
numbered pins, an ALSO column, a red-bordered DATE CHECK box, a HOW SURE
legend, and a sources footer. **37 stories** across 6 regions.

## The three heroes

1. **Macy's 100th Thanksgiving parade postponed** — first weather
   postponement in parade history; gusts to 60 mph ground the balloons,
   the centenary march moves to Sat 28 Nov, 08:30 ET. (Reuters / CNN)
2. **India marks 18 years since 26/11** — Mumbai honours the 166 killed
   in the 2008 attacks, with tributes at the Taj and the Gateway of India.
   (ANI / Mirror Now)
3. **Gukesh draws Game 3 in 60 moves** — the world champion's Rio
   Variation surprise (5...Be7) costs Sindarov an hour on the clock, but
   the World Chess Championship thriller ends level at 1.5-1.5.
   (Chess.com / ChessBase)

Other stories include the Gaza strike, the Kyiv mall missile, the Bogor
gold-mine flood (13 dead, 13 missing), the FCC clearing 1m SpaceX orbit
satellites, UK net migration falling to 77,000, the Bangkok oil depot
blast, the Hormuz tanker-mine claim, and the global markets rebound
(STOXX +1.6%, MSCI +0.4%, Nvidia -3.91% at $149.30).

## DATE CHECK — deliberately left out (not 26 Nov news)

Shenzhou-24 launch (25 Nov) · Cartagena hostages freed (25 Nov) ·
Belgium general strike (23 Nov) · UNRWA funding row (not 26 Nov) ·
Nvidia shares -3.91% (Wed close, 25 Nov).

## How it is built

- `gen.py` renders `entry.png` (1024x1024, Pillow) at build time: every
  scene is drawn from shapes — balloons, the Taj, a chessboard, a tanker,
  a market chart — plus a dotted world map whose numbered pins sit on the
  right cities (Cologne, not Berlin; Khasab; Bogor; Mumbai; Geneva).
- `main.py` is standard-library only: it copies `entry.png` straight to
  `$MAKEFUN_OUTPUT_DIR/entry.png` with `shutil.copyfile` (mode 0644).

## Verification (stdlib-venv simulation)

Simulated the grader: fresh venv without Pillow, different working
directory, empty output dir, read-only copy of the repo.

- `main.py` exit code: **0**
- Output sha256 matches `entry.png` in the repo:
  `76bf368ddf798c605316ddc2ab5931b1838db7f979e1e72399c2497c71bd007c`
- Output size: **168868 bytes** (under the 1 MiB cap), 1024x1024 px
- Output mode: **0644**, readable by another user (`nobody` read OK)

## Run it

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
