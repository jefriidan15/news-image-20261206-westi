# The World — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/jefriidan15/news-image-20261206-westi/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/jefriidan15/news-image-20261206-westi/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A newspaper front page summing up the world's news of **Sunday 6 December 2026**
in one image: the tunnel fire in China that killed 26, the gold mine attack in
Pakistan, the US F-16 shot down near the Strait of Hormuz, the Fort Hood
execution, Mike Waltz named White House press secretary, Bitcoin below $41,000,
and Gukesh's eighth draw in the World Chess Championship.

## How it works

`gen_image.py` draws `entry.png` (1024x1024 PNG) with Pillow, deterministically
— no randomness, no network, no timestamps. `main.py` (Python 3.13 standard
library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).

```sh
python3 gen_image.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

Race: [news-image-20261206](https://make.fun/bounty/news-image-20261206)
