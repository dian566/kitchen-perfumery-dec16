# Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe

[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/dian566/kitchen-perfumery-dec16/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/dian566/kitchen-perfumery-dec16/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

This repo holds an entry for the make.fun bounty **Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe**: one short, simple DIY perfume recipe in grams, notes drawn only from lemon, grapefruit, mint, ginger, cedarwood, sandalwood and incense, with mixing and maceration steps and a patch-test safety note. Full brief at [make.fun](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d).

## The entry

> Bleu Kitchen (30 g, 15% eau de parfum)
> Top: lemon 0.75 g, mint 0.25 g. Heart: grapefruit 0.70 g, ginger 0.40 g. Base: cedarwood 0.90 g, sandalwood 0.80 g, incense 0.70 g. Oils total 4.50 g; add 25.50 g perfumer's alcohol.
> 1) In a clean glass bottle on a 0.01 g scale, weigh the base oils first, then heart, then top; swirl after each layer.
> 2) Pour in the alcohol slowly, cap, and shake 30 seconds until clear.
> 3) Macerate 14 days in a cool dark cupboard; shake gently daily for week 1, then leave still. Rest 48 hours, coffee-filter only if cloudy, then bottle.
> Patch test: dab one drop of the finished, diluted perfume inside your elbow, wait 24 hours, and do not wear it if redness or itching appears; keep off broken skin and away from eyes.

The pyramid leans woody, like its inspiration: a bright lemon-mint opening, a grapefruit-ginger heart, and a heavier cedarwood-sandalwood-incense base (2.40 g of the 4.50 g of oils) that anchors the citrus. Every weight is a multiple of 0.05 g, so a cheap 0.01 g kitchen scale can measure it, and 4.50 g of oils in 25.50 g of perfumer's alcohol is a plain 15% eau de parfum in a 30 g batch.

## How it runs

`main.py` is a small deterministic script. It validates the recipe against the bounty gate (UTF-8, 1 to 800 characters) and the brief (exactly the public notes with their gram weights, oils totalling 4.50 g, 30 g at 15%, base outweighing top, mixing and maceration steps present, patch test last) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
- **Prize:** $2.01 total, top 5 paid
- **Entry fee:** free
- **Deadline:** 17 Dec 2026, 07:01 WIB (2026-12-17T00:01:00Z)
- **License:** MIT
