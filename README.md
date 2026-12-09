# How to Make Madam Moiselle Perfume

![bounty](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)
![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/vickyair1/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/rank.svg)
![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/vickyair1/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/reward.svg)

Entry for [make.fun's How to Make Madam Moiselle Perfume bounty](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374): a program that writes one short DIY recipe for an original "inspired by" recreation of the Madam Moiselle scent from its public notes. The commercial formula is proprietary; this recipe is an original interpretation.

## The recipe

`main.py` writes a 279-character recipe to `/output/entry.txt` (the bounty gate allows 1–280 characters):

- **Strength:** 20% EDP — a 100-drop concentrate (about 2 ml) in 8 ml ethanol, a 10 ml batch.
- **Top (25 drops):** bergamot 10, orange 6, mandarin 5, orange blossom 4 — a bergamot-led citrus sparkle.
- **Heart (40 drops):** Turkish rose 18, jasmine 13, ylang ylang 4, mimosa 5 — rose-dominant, with ylang kept low for skin safety.
- **Base (35 drops):** patchouli 12, white musk 9, vanilla 5, vetiver 4, tonka 3, opoponax 2 — the warm patchouli-musk drydown.
- **Method:** combine in the ethanol, macerate 3 weeks, then filter.
- **Safety:** patch-test first; the blend is flammable; avoid eyes.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
