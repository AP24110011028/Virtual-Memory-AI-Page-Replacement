# Hybrid post-evaluation diagnostics

The hybrid uses only Original-GRU scores and causal recency. This report reads frozen results after policy decisions; it does not alter inference.

| Dataset | Frames | Fault change vs GRU | LRU fallbacks | Mean latency (µs) |
|---|---:|---:|---:|---:|
| GCC | 4 | -466 | 3.46% | 130.54 |
| GCC | 8 | -378 | 9.47% | 140.73 |
| GCC | 16 | -915 | 19.93% | 159.73 |
| GCC | 32 | -1553 | 28.97% | 194.96 |
| GCC | 64 | -1213 | 43.87% | 264.00 |
| SWIM | 4 | +486 | 4.51% | 131.50 |
| SWIM | 8 | +651 | 9.17% | 140.11 |
| SWIM | 16 | -3476 | 17.76% | 162.26 |
| SWIM | 32 | -3121 | 27.81% | 193.14 |
| SWIM | 64 | -1505 | 41.66% | 305.27 |

Improved configurations: **8**. Degraded configurations: **2**.

Fallback usage rises with resident-set size, consistent with more low-confidence GRU rankings. The two regressions are SWIM-4 and SWIM-8; both must remain visible in the adoption decision.
