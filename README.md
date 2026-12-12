# 108 Drops, 30 ml, 21 Days: A Home Saffron-Amberwood Blend

[![make.fun bounty](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/banggipalok-coder/baccarat-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/banggipalok-coder/baccarat-home-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

An original inspired-by home perfume recipe recreating the public notes of Baccarat Rouge 540 — saffron and jasmine on top, amberwood and ambergris in the heart, fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base — as a mixable 30 ml batch at about 18% parfum strength. It is not the commercial formula, not a copy, and not affiliated with the brand. The full recipe in `entry.txt` gives materials and where to buy them, proportions in drops and millilitres, mixing order, dilution, 21 days of maceration, application, storage, safety notes, and a tuning tip.

## Why it works

Each public note is rebuilt with a hobbyist-available material:

- **Saffron** — a 10% saffron accord or tincture, added last so its dry, leathery sparkle stays on top.
- **Jasmine** — jasmine sambac absolute 10% lifted by hedione, which gives the clean, radiant floral diffusion the scent is known for.
- **Amberwood and ambergris** — Ambrox Super / ambroxan 10% as the largest single share, warmed by a labdanum-benzoin amber accord, for the smooth woody-amber heart.
- **Ambroxan** — the same ambroxan carries the mineral, skin-like ambergris facet and the long drydown.
- **Fir balsam** — fir balsam absolute 20% for a resinous, slightly sweet conifer depth in the base.
- **Cedar** — cedarwood Virginia oil for dry woody structure that keeps the sweetness from turning cloying.
- **Sugar cane** — ethyl maltol 10%, pre-dissolved, for the burnt-sugar, cotton-candy sweetness.
- **Oakmoss** — low-atranol oakmoss absolute 10% in a small share for mossy depth, kept low for skin safety.

Base-first mixing, dilution to 30 ml, and 21 days of maceration let the sharp saffron soften into the amber base, which is what makes the blend read as faithful while staying genuinely mixable at home.

## How to run

```bash
python3 main.py
```

`main.py` (Python 3, standard library only) validates the recipe — plain ASCII, all required sections, every public note, at least five numeric proportions, the inspired-by disclaimer, and a 350–450 word count — cross-checks `entry.txt` byte-for-byte, writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set (otherwise `/output/entry.txt` if writable, else `./output/entry.txt`), round-trip verifies it, and prints the word and character counts. It exits non-zero on any failure.

## Files

- `entry.txt` — the full recipe entry (415 words).
- `main.py` — validator and emitter for the entry.
- `README.md` — this file.
- `LICENSE` — MIT licence.
- `.makefun/owner.json` — make.fun payout wallet.
- `.gitignore` — ignores generated output.
