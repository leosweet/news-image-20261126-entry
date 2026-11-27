# news-image-20261126 — The World in One Picture

An editorial infographic summing up the world news of **Thursday 26
November 2026** in a single 1024×1024 image.

## What the image shows

Masthead: "THURSDAY 26 NOVEMBER 2026 — THE WORLD IN ONE PICTURE", then
six stories from that day, each with a drawn pictogram, a headline and a
one-line summary, plus an "ALSO ON 26 NOVEMBER" strip:

1. **Kyiv** — Russian ballistic missiles hit a shopping centre and two
   buildings overnight; seven people wounded, the mayor says.
2. **Strait of Hormuz** — Two tankers catch fire after reported mine
   strikes off Oman; Iran's Guard says they took an unauthorised route.
3. **Cairo** — A fuel tanker overturns and explodes on the ring road;
   31 killed, 27 vehicles charred.
4. **Brussels** — EU leaders debate the 2028–2034 budget and a EUR 45
   billion loan for Ukraine in 2027, divided over who pays.
5. **North Korea** — Kim Jong Un urges wider use of tactical nuclear
   weapons across more domains, state media reports.
6. **Eastern Congo** — Ebola cases pass 12,000, government data shows,
   as fighting disrupts containment.

Also: UK net migration falls to 77,000 (lowest since 1997 outside
Covid); Nvidia halts server shipments to four Southeast Asian countries,
a report says; US markets shut for Thanksgiving.

Every story was verified against reporting dated 26 November 2026
(Reuters, AP, Al Jazeera, Straits Times, NDTV, Augerton Digest). Claims
are attributed where they come from ("the mayor says", "state media
reports", "a report says"). The US tariff announcement of 25 November
was deliberately left out: it is 25 November news, not 26 November's.

## How it was built

`render.py` draws the whole image programmatically with Python + PIL
(Liberation Sans) — masthead, story cards, pictograms and footer are all
drawn shapes and rendered text, so nothing is garbled. `main.ts` (Node
22, standard library only, no network) copies `entry.png` to
`MAKEFUN_OUTPUT_DIR` (default `/output`).

## Validate

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`entry.png` is 1024×1024 and under 1 MiB; two runs produce byte-identical
files.
