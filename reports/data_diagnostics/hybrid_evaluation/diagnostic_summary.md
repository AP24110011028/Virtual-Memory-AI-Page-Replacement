# Original GRU diagnostic summary

Mode: **full validation**.

Original GRU SHA-256: `89a29a6c58c530e8026b97f92b7119030f8ccded440c224fe1e3786a3dd854fe`

The checkpoint loaded successfully with **105,841 parameters**.

The table below summarizes archived causal replacement diagnostics. Predictions were made first from history; actual reuse and OPT were calculated afterward only for offline error analysis.

| Dataset | Frames | Decisions | Different from OPT | Agreement | GRU faults |
|---|---:|---:|---:|---:|---:|
| GCC | 4 | 34785 | 17522 | 49.63% | 34789 |
| GCC | 8 | 23648 | 15752 | 33.39% | 23656 |
| GCC | 16 | 17541 | 14066 | 19.81% | 17557 |
| GCC | 32 | 13366 | 11942 | 10.65% | 13398 |
| GCC | 64 | 9407 | 9079 | 3.49% | 9471 |
| SWIM | 4 | 48520 | 18772 | 61.31% | 48524 |
| SWIM | 8 | 33885 | 19902 | 41.27% | 33893 |
| SWIM | 16 | 22090 | 20642 | 6.56% | 22106 |
| SWIM | 32 | 10097 | 9547 | 5.45% | 10129 |
| SWIM | 64 | 4604 | 4600 | 0.09% | 4668 |

OPT is a theoretical oracle and is not an inference competitor with equal information.
