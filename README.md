# The World Today — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Tigapandax/news-image-20261127-r2-akun1/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Tigapandax/news-image-20261127-r2-akun1/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A dark-slate atlas page that packs Friday 27 November 2026 into
one frame: the EU leaders deadlocked on the Ukraine loan and the
budget, Hormuz tension lifting Brent toward $100, Russia's 155
drones overnight, the Karachi building collapse, Ebola passing
12,000 cases, a hung parliament in New Zealand, Spain voting on
Sunday — and the rest of the day, down in the strip.

Bounty: https://make.fun/bounty/news-image-20261127

## How the page is organised

A front page, not a collage. The day's biggest story (Brussels)
takes the wide lead panel; three more stories share a row of light
cards below it; three shorter items sit in a row of dim tiles;
whatever else still mattered runs along the "Also today" strip at
the bottom.

## The stories on the page

- **Lead — Brussels:** after 12 hours of talks, EU leaders end the
  summit with no deal on the 2028–2034 budget and no decision on a
  €45 billion loan for Ukraine until December.
- **Oil:** Hormuz tension lifts Brent crude toward $100 — near
  $97.71 a barrel after tanker attacks and strikes on Saudi energy
  sites.
- **Ukraine:** Russia launches 155 drones overnight, 83 of them
  jet-powered Shaheds; 110 are downed, 27 sites hit, one man killed
  in Zaporizhzhia.
- **Pakistan:** the Baloch Colony building collapse toll in Karachi
  rises to seven; 14 people are still missing.
- **Africa:** Congo Ebola cases pass 12,000 — 12,021 infections and
  5,904 deaths — as fighting in Ituri drives responders out.
- **New Zealand:** the coalition holds 65 of 130 seats, one short
  of a majority; the Opportunity Party, new with 7 seats, decides
  the next government.
- **Spain:** conservatives lead the snap election on Sunday; Vox
  could enter government for the first time since Franco.
- **Also today:** Trump says he asked Putin to pull back in Europe;
  Erdogan approves the Mecca defence pact; Kim vows a bigger
  nuclear arsenal; Israeli strikes kill 10 in Gaza; Norse Atlantic
  files for bankruptcy; Thanksgiving storms leave 800,000+ without
  power.

## Painting the poster

```sh
python3 draw.py
```

That renders `entry.png` (1024×1024 px) with Pillow; the build step
needs nothing else.

## Shipping the entry

```sh
python3 main.py
```

`main.py` is standard library only. It places `entry.png` into
`$MAKEFUN_OUTPUT_DIR`, falling back to `/output` when the variable
is not set.

## Contents

- `draw.py` — paints the poster with Pillow (build time only).
- `main.py` — ships the finished `entry.png` as the entry (stdlib only).
- `entry.png` — the rendered poster, 1024×1024 px.
- `LICENSE` — MIT.
