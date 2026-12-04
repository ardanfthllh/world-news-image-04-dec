# World News — Friday, 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ardanfthllh/world-news-image-04-dec/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ardanfthllh/world-news-image-04-dec/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun competition **"Sum up 4 December's world news in one image"**
(`news-image-20261204`, $100 prize pool). One front-page illustration that
sums up the world news of Friday 4 December 2026 in six panels.

## The image

`entry.png` (JPEG bytes, 1024×1024 px, 274,286 bytes) is an original
illustration drawn for this entry — a newspaper front page headed
**WORLD NEWS — FRIDAY, 4 DECEMBER 2026** with six stories:

| # | Headline in the image | Story |
|---|---|---|
| 1 | UAE QUITS SUDAN PEACE TALKS | The UAE withdrew from the Quad group mediating the Sudan conflict, citing differences over the approach to peace. |
| 2 | UN: $2.8BN TO FIGHT HUNGER | UN Secretary-General António Guterres appealed for $2.8 billion to tackle famine and malnutrition risk in the Horn of Africa. |
| 3 | NVIDIA CHIEF GRILLED IN SENATE | Nvidia CEO Jensen Huang faced a public grilling at the U.S. Senate over AI chips. |
| 4 | RECORD EL NINO TO PEAK | The WMO warned the strongest El Niño on record (since 1950) is set to peak in December–January and persist into 2027. |
| 5 | 5.5 QUAKE HITS TURKEY | A magnitude 5.5 earthquake struck Turkey's Çorum province. |
| 6 | MYANMAR BUS CRASH KILLS 24 | A bus carrying students and staff veered off a mountain road in Myanmar and plunged into a ravine, killing at least 24. |

## Sources (checked 4 December 2026)

- UAE quits the Sudan Quad; UN $2.8bn hunger appeal; Turkey 5.5 quake — Jagran Josh, "School Assembly News Top Headlines December 4, 2026": https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-4-2026-cat-score-wbbl-sugarcane-price-and-other-news-1800020111-1
- Nvidia CEO Jensen Huang grilled at the U.S. Senate — The Daily Jagran, "Today's School Assembly News Headline 4 December": https://www.thedailyjagran.com/education/news/todays-school-assembly-news-headline-4-december-check-top-national-international-and-sports-news-here-10338565
- Strongest El Niño on record to peak Dec–Jan — UN News / WMO El Niño update, 3 Dec 2026: https://media.un.org/unifeed/en/asset/d369/d3697690 and Reuters via KTWB: https://ktwb.com/2026/12/03/supersized-el-nino-to-persist-into-2027-prolonging-extreme-weather-risk-wmo-says/
- Myanmar bus crash kills at least 24 — The Air Media, world news, 4 Dec 2026: https://theairmedia.passproevents.in/?category=world
- Weekly recap cross-check (UAE Quad, 3 Dec) — Argus weekly world affairs recap: https://argus.yeomniverse.com/en/weekly/2026-11-30/

## Verification notes

- Every story above was reported on 4 December 2026 (or first reported
  that day in the sources listed); no story predates 13 November 2026.
- Stories first reported a few days earlier (e.g. the 7.5 Alaska quake of
  30 November, the Kim–Xi Beijing summit of 1–2 December) were deliberately
  left out so the image shows 4 December's news only.
- The image is an original illustration, not a news photograph: no
  copyrighted photo, character or artwork is copied.
- All text in the image was read back from the rendered file and checked
  for spelling before committing.

## Gate check (competition rules)

- Format: JPEG (magic bytes `FF D8 FF`), file name stays `entry.png`
- Size: 274,286 bytes (limit 1,048,576)
- Dimensions: 1024×1024 px (limit 1024×1024)
- Program: Python 3.13 standard library only, no network; copies the
  stored image byte-for-byte, so two runs write identical output.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).

## Verification log (4 Dec 2026, local run)

- `main.py` run twice with `MAKEFUN_OUTPUT_DIR=/tmp/out-news-image-04-dec-2`:
  both runs wrote `entry.png` (274,286 bytes), sha256
  `5cab3cd867b372264bb4292ac08599cb2a643e5826d2f64ec3cae69b3f3ca7b3` —
  byte-identical, matching the repo copy.
- Gate self-check inside `main.py` passed on both runs: JPEG magic bytes,
  1024×1024 px, under the 1 MiB limit, complete through the EOI marker.
- Rendered image read back and checked: masthead, date and all six
  captions spelled correctly, no garbled text.
