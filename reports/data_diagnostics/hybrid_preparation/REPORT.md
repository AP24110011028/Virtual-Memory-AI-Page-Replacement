# GRU/LRU hybrid preparation — data diagnostics

## Frozen GRU versus LRU

| Dataset | Frames | GRU faults | LRU faults | GRU − LRU | Winner |
|---|---:|---:|---:|---:|---|
| GCC | 4 | 34789 | 36408 | -1619 | GRU-AI |
| GCC | 8 | 23656 | 25295 | -1639 | GRU-AI |
| GCC | 16 | 17557 | 17658 | -101 | GRU-AI |
| GCC | 32 | 13398 | 12928 | +470 | LRU |
| GCC | 64 | 9471 | 9117 | +354 | LRU |
| SWIM | 4 | 48524 | 53101 | -4577 | GRU-AI |
| SWIM | 8 | 33893 | 43536 | -9643 | GRU-AI |
| SWIM | 16 | 22106 | 26576 | -4470 | GRU-AI |
| SWIM | 32 | 10129 | 7504 | +2625 | LRU |
| SWIM | 64 | 4668 | 3167 | +1501 | LRU |

GRU loses to LRU in: **GCC-32, GCC-64, SWIM-32, SWIM-64**.

## Ranking ambiguity evidence

Margins and ambiguity below describe archived Original-GRU decisions. They are diagnostic evidence, not a hybrid threshold.

| Dataset | Frames | Decisions | Median score margin | Ambiguous fraction |
|---|---:|---:|---:|---:|
| GCC | 4 | 34785 | 51.404 | 3.48% |
| GCC | 8 | 23648 | 85.666 | 9.13% |
| GCC | 16 | 17541 | 125.324 | 18.29% |
| GCC | 32 | 13366 | 198.719 | 24.79% |
| GCC | 64 | 9407 | 372.995 | 30.23% |
| SWIM | 4 | 48520 | 34.761 | 3.32% |
| SWIM | 8 | 33885 | 65.312 | 6.80% |
| SWIM | 16 | 22090 | 87.538 | 12.31% |
| SWIM | 32 | 10097 | 135.607 | 20.73% |
| SWIM | 64 | 4604 | 299.958 | 29.47% |

## Causal feature candidates

- Normalized LRU recency rank among current residents.
- GRU top-two score margin as a confidence signal.
- Agreement or disagreement between the GRU victim and LRU victim.
- Candidate cumulative and recent-window frequency already available from history.
- Previous completed reuse interval and current resident-set pressure.

All candidates are available at decision time. Actual next use and OPT decisions are excluded from hybrid inference.

## Interpretation

A hybrid is supported as a controlled research question because LRU wins the four frozen 32/64 configurations while GRU wins every 4/8/16 configuration. These frozen outcomes must not define a frame-count switch. Any gate or threshold must be selected exclusively on validation decisions.
