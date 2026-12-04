[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/A156413/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/A156413/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# Kyiv mourns as mall strike kills four on third day of daylight attacks

![World news poster for 4 December 2026](entry.png)

A one-page newspaper poster for Friday, 4 December 2026. The lead story
is the Russian strike on a Kyiv shopping mall that killed four people on
the third straight day of daylight attacks; the rest of the page covers
the Nvidia Senate grilling, Kim Jong Un's return from China, Rubio's
warning on Russia, and the World Chess Championship.

## The stories

- **Lead — Russian strike on Kyiv shopping mall kills four.** A Russian
  aerial attack hit a shopping mall in the Ukrainian capital on Thursday,
  killing four people, Mayor Vitali Klitschko said, after two days of
  heavy attacks that killed and injured dozens. Kyiv declared 4 December
  a day of mourning for the victims. Source: Reuters.
- **Nvidia — CEO grilled by US senators over chips diverted to China.**
  Jensen Huang told a Senate committee that computers containing Nvidia
  AI chips had been smuggled into China through a complex supply chain,
  while senators from both parties said he had endangered US national
  security. Source: Reuters.
- **China — Kim returns home after first state visit.** Kim Jong Un
  returned home on Friday after concluding his first state visit to China
  and said the trip had advanced relations between the two countries to
  a new stage. Source: Reuters.
- **Ukraine diplomacy — Rubio: Russia not serious about a peace deal.**
  US Secretary of State Marco Rubio told NATO counterparts that Russia
  has not been serious about negotiating a settlement, and warned the war
  threatens to spill over into a broader conflict. Source: Wall Street
  Journal (via Jerusalem Post).
- **Sport — Gukesh draws Game 7 at the World Chess Championship.**
  India's defending champion D Gukesh drew against Uzbekistan's Javokhir
  Sindarov in Geneva, ending a two-game losing streak.
  Sources: Times Now, Economic Times.

Also noted on the day: the US Senate cleared the bill to release more
Epstein files; India's parliament passed the delimitation and women's
reservation bills; the UAE withdrew from the Quad on Sudan; a magnitude
5.5 earthquake struck Turkey's Çorum province; Russia summoned the UK
and French ambassadors over a fake Macron–Burnham call transcript.
Sources: ABP Live, Jagran Josh, Reuters, Times Now.

## How it was made

- `entry.png` (1024x1024) is an AI-generated newspaper poster for the
  day's news, resized and palette-quantized locally with Pillow to keep
  it compact while the masthead, headline and captions stay legible.
- `main.py` (standard library only) validates the poster — PNG magic,
  IHDR size 1024x1024, 8-bit palette/RGB/RGBA, IEND trailer — then copies
  it to `MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.png` with mode
  0644 and byte-identical contents. Run it with `python3 -P -s main.py`.

## Licence

MIT — see [LICENSE](LICENSE).

---

Built for the [make.fun news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204).
Try make.fun yourself: https://make.fun/?ref=vr99z7h1
