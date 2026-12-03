# News Image — 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/asp033/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/asp033/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

An entry for the [make.fun](https://make.fun) competition
[news-image-20261203](https://make.fun/bounty/news-image-20261203):
**"Sum up 3 December's world news in one image."**

`entry.png` is a newspaper front page for **Thursday, 3 December 2026**,
with six panels:

- **China** — Kim Jong Un arrives in Beijing for his first state visit
  to China in 15 years, for talks with Xi Jinping.
- **Mauritania** — A migrant boat carrying about 300 people capsizes
  off the coast; at least 224 people are dead.
- **United States** — The Senate passes the Epstein files bill, sending
  it to President Trump's desk.
- **Ukraine** — A Russian missile hits a bus station in Kharkiv,
  killing 17 people.
- **United States** — Nvidia chief Jensen Huang is grilled on Capitol
  Hill over the company's advanced AI chips reaching Chinese firms.
- **Germany** — Berlin plans a €6.7 billion space defence package.

## How it works

`main.py` (Python 3, standard library only) copies the bundled
`entry.png` to `/output/entry.png`, after checking it is a whole JPEG
within the 1 MiB and 1024×1024 limits. It clears only the contents of
the output directory, never writes outside it, and writes identical
bytes on every run.
