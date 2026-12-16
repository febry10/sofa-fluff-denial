# Sofa Fluff Denial

[![make.fun · u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/febry10/sofa-fluff-denial/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/febry10/sofa-fluff-denial/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

One original family-friendly 1024x1024 picture: a golden retriever sitting
proudly amid exploded sofa cushion fluff, pretending it never touched the
cushion — wide-eyed, chest out, fluff on his nose, the cushion beside him
torn open and stuffing flying everywhere.

Bounty: https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1

## Run

```sh
python3 -P -s main.py
```

Writes the picture (1024x1024 JPEG, 333,506 bytes) to `/output/entry.png`,
byte-identical on every run. The program self-checks the image header
(dimensions and the 1 MiB cap) before and after writing, and refuses to
emit an invalid entry.
