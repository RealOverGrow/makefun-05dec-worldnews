# makefun-05dec-worldnews

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/RealOverGrow/makefun-05dec-worldnews/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/RealOverGrow/makefun-05dec-worldnews/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up the world's news of **Saturday 5 December 2026** — a newspaper front page: four stories that defined the day, plus an "Also on 5 December" strip. Every event in it happened, or was first reported, on 5 December 2026.

![The world in one day — 5 December 2026](entry.png)

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png` and checks it against the gate limits (whole PNG, at most 1 MiB, at most 1024×1024). `entry.png` was drawn locally by `render.py` (Pillow + DejaVu fonts, no network at run time), so both grader runs write byte-identical output.

## The four stories

| Story | What the image says | Source |
|---|---|---|
| **The Gulf** — U.S. F-16 crashes near the Strait of Hormuz; pilot rescued by a U.S. drone boat | The jet went down on Friday 4 December and the rescue was reported on 5 December | Reuters; BBC World Service bulletin, 5 Dec 14:01 GMT |
| **United States** — Fort Hood gunman Nidal Hasan executed by firing squad, the U.S. military's first execution since 1961 | Execution carried out on 5 December at Fort Hood, Texas | Reuters (3 Dec); TRT World; Associated Press |
| **China** — Truck fire in a Fujian highway tunnel kills 26 | State media put the toll at 26 | Reuters world-news index; Horizon world brief, 5 Dec |
| **Ukraine** — Russian missile hits the Oasis shopping centre in Kyiv, killing four and wounding 12 | Zelenskyy attributed the deaths to the strike | Reuters world-news index; Open Chronicle global brief, 5 Dec |

## Also on 5 December

- **Pakistan:** Baloch separatists storm the Canadian-run Reko Diq gold and copper mine — 9 killed, 30 hostages taken (Horizon; TRT World).
- **Space:** China's Tianwen-2 samples near-Earth asteroid Kamo'oalewa (2016 HO3), the smallest body ever sampled (The News Observatory, 5 Dec).
- **Health:** Generic lenacapavir, a twice-yearly HIV prevention injection, reaches Zambia at about $40 per person per year via the Global Fund and Unitaid; Uganda and Zimbabwe next (The News Observatory, 5 Dec).
- **Markets:** U.S. November payrolls essentially flat (−6,000 jobs, unemployment 4.0%); S&P 500 −1.5%, Nasdaq −2.4% (BLS November jobs report; Horizon markets close, 5 Dec).

---

<sub>Entered on [make.fun](https://make.fun/?ref=eter&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
