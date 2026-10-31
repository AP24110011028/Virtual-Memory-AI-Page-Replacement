# GRU-V2 ranking diagnostic validation

Checkpoint: `0b04ba9bf1fc98445d59b05280e6fac2f26334772e4c147f7a58128484066617` (verified).

V2 preserves the Original-GRU architecture and causal feature pipeline. Its controlled change is the pairwise ranking term in training.

| Dataset | Frames | Original agreement | V2 agreement | Change (pp) |
|---|---:|---:|---:|---:|
| GCC | 4 | 49.63% | 51.27% | +1.65 |
| GCC | 8 | 33.39% | 34.05% | +0.66 |
| GCC | 16 | 19.81% | 22.85% | +3.04 |
| GCC | 32 | 10.65% | 10.14% | -0.51 |
| GCC | 64 | 3.49% | 2.95% | -0.54 |
| SWIM | 4 | 61.31% | 62.78% | +1.47 |
| SWIM | 8 | 41.27% | 30.91% | -10.36 |
| SWIM | 16 | 6.56% | 5.78% | -0.78 |
| SWIM | 32 | 5.45% | 1.18% | -4.26 |
| SWIM | 64 | 0.09% | 0.04% | -0.05 |

Ranking agreement weakened in: **GCC-32, GCC-64, SWIM-8, SWIM-16, SWIM-32, SWIM-64**.

This post-decision comparison uses OPT only as an offline oracle; neither GRU receives future references during inference.
