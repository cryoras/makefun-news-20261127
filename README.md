# The World in One Day — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/cryoras/makefun-news-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/cryoras/makefun-news-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A single newspaper-style image for [make.fun's 27 November news bounty](https://make.fun/bounty/news-image-20261127). This **early edition, compiled around 02:25 UTC on Friday 27 November 2026**, combines two Friday developments with four consequential continuing stories first reported Thursday. Every earlier story carries an explicit date in the image. This is a snapshot of the available coverage, not a retrospective of the entire completed day.

![The World in One Day, Friday 27 November 2026](entry.png)

The cream, black and red composition uses a numbered sketch world map, one full-width lead with an oil carrier, two medium briefs with a treatment scene and a real inflation comparison, and three short briefs with distinct radar, arrivals-terminal and storm drawings. All illustrations and map coastlines are authored in Pillow; there are no downloaded images, remote assets, or generated image dependencies.

## Stories and dates

1. **Gulf attacks keep oil on edge — Friday 27 November trading.** Brent held near the month's high, with oil heading for its first weekly gain this month amid threats to Middle East supply. The underlying attacks are explicitly tagged **reported Thursday 26 November**. [Reuters via StreetInsider](https://www.streetinsider.com/Reuters/Brent+trades+near+months+high+as+Mideast+conflict+threatens+supply/27404899.html), [Bloomberg](https://www.bloomberg.com/news/articles/2026-11-26/latest-oil-market-news-and-analysis-for-nov-27).
2. **Congo Ebola cases top 12,000 — reported Thursday 26 November.** Government figures show 12,021 confirmed cases and 5,904 deaths; fighting disrupts containment. [AP](https://apnews.com/article/congo-ebola-outbreak-violence-0a0bc05d76d3278319472178a16be14b), [Reuters via CNBC Africa](https://www.cnbcafrica.com/2026/congos-ebola-cases-exceed-12000-as-responders-struggle-to-contain-outbreak).
3. **Tokyo core inflation reaches 2.9% — released Friday 27 November in Japan.** November's annual core CPI, excluding fresh food, rose 2.9%; the chart compares that observation with the BOJ's 2% inflation target. UTC article URLs may contain 26 November because of the time-zone difference. [Reuters via CNA](https://www.channelnewsasia.com/business/tokyo-nov-core-cpi-rises-29-yryr-6586106), [Bloomberg](https://www.bloomberg.com/news/articles/2026-11-26/tokyo-inflation-accelerates-keeping-boj-wary-of-price-pressure), [Sankei](https://www.sankei.com/article/20261127-C7E7N5CPAFKTNORUFDYUFDFJ4U/).
4. **Two Italians killed in Kuwait — Thursday 26 November.** Two technicians died at an air-defence site. Italy and Kuwait blame Iran; Tehran denies involvement. [BBC](https://www.bbc.com/news/articles/c39w9y5dx4k5o), [Reuters via NBC](https://www.nbcnews.com/world/middle-east/two-italians-killed-attack-kuwait-site-iran-denies-involvement-rcna611491), [Italian foreign ministry](https://www.esteri.it/it/sala_stampa/archivionotizie/comunicati/2026/11/attacco-con-droni-in-kuwait-due-cittadini-italiani-deceduti/).
5. **UK net migration falls to 77,000 — released Thursday 26 November.** A provisional annual net estimate for the year ending June 2026, not a daily arrivals count. [BBC](https://www.bbc.com/news/articles/cq36gj12n0l3o), [Reuters via Arab News](https://www.arabnews.com/world/uk-net-migration-falls-to-almost-three-decade-low-excluding-pandemic-slump-3014159), [ONS](https://blog.ons.gov.uk/2026/11/26/behind-the-numbers-what-is-driving-the-latest-fall-in-net-migration/).
6. **Storm darkens US holiday — Thursday 26 November, continuing into Friday.** East Coast flooding, outages and disrupted holiday flights. Rolling numerical totals are deliberately omitted. [AP](https://apnews.com/article/thanksgiving-weather-storm-macys-king-tides-e8bc9bc454c933dacffe89b1139c4d3c), [Reuters via Investing.com](https://www.investing.com/news/commodities-news/thanksgiving-storm-knocks-out-power-disrupts-flights-on-us-east-coast-5052706).

See [the research ledger](build/FACTS.md) for timezone notes, source independence, quantitative checks and excluded stale stories. Reporting was researched with Exa and Tavily; neither is used by the renderer or entrypoint.

## Render locally

Python 3 and Pillow 10.2.0, with Liberation Serif and Liberation Sans fonts installed at `/usr/share/fonts/truetype/liberation/`:

```sh
python3 build/render.py
```

The script draws at double resolution and downsamples to a 1024×1024 RGB PNG. It checks text widths, page bounds and the 1 MiB size limit. It uses fixed geometry, verified captions and no random values, clock, network, CDN or external assets other than the specified local fonts. Repeated runs produce identical bytes in the stated environment.

## Run the entry

Node.js 22.18 or later, standard library only:

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the committed picture beside the module into the chosen output directory as `entry.png`, creating the directory when needed. Without the override it writes `/output/entry.png`. The runtime needs no Python, fonts, packages or network. It resolves its input relative to the module, independent of the caller's working directory.

## License

MIT; see [LICENSE](LICENSE). Wallet ownership is declared in `.makefun/owner.json`.
