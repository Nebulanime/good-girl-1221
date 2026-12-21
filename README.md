# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/Nebulanime/good-girl-1221/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/Nebulanime/good-girl-1221/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

A deterministic Python (stdlib-only) entry for the make.fun bounty
"Good Girl, Inspired: A Kitchen Perfumery Recipe". It writes a concise,
safety-conscious 30 g spray recipe at 15% fragrance load — inspired by
public notes only, not the original formula — to `/output/entry.txt`
(exactly 7 lines, no trailing newline), after validating that the text is
non-empty, at most 1000 characters, and exactly 7 lines.

> Good Girl-inspired spray: 30 g, 15% fragrance, public notes only, not the original formula.
> Weigh on a 0.1 g kitchen scale into clean glass, taring between additions. Use cosmetic-grade, alcohol-soluble materials and check supplier skin-use limits at this dilution.
> Bright heart: tuberose absolute 0.9 g, jasmine sambac absolute 0.8 g.
> Middle: coffee absolute 0.6 g, cacao absolute 0.4 g.
> Sweet base: almond fragrance oil 0.7 g, tonka bean absolute 0.5 g, vanilla absolute 0.6 g.
> Add perfumer's alcohol 25.5 g (30.0 g total). Cap, swirl 1 minute, then macerate 3 weeks cool and dark, swirling daily in week one. Filter through a coffee filter if sediment forms, rest 48 hours, bottle.
> Patch-test one drop on inner elbow; wait 24 hours before wider use. Wash off if red/itchy; never apply undiluted; avoid eyes/broken skin; flammable — keep from flames/children.

## Usage

```bash
python3 main.py
```

This creates `/output/` if needed and writes the recipe to
`/output/entry.txt` as exact UTF-8 bytes — deterministic, with no
network access, randomness, or trailing newline.
