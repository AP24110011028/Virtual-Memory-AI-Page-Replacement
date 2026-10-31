# Comprehensive Algorithm Analysis

## Scientific scope

All numbers are frozen measurements on the same final 150,000 references of GCC and SWIM for each frame count. OPT is shown separately as an offline oracle because it uses future references. No model was trained and no policy was changed for this analysis.

## Complete page-fault comparison

| Dataset | Frames | FIFO | LRU | LFU | OPT (oracle) | Original GRU | GRU-V2 | GRU-LRU Hybrid | Best causal |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GCC | 4 | 44,902 | 36,408 | 76,228 | 27,605 | 34,789 | 35,264 | 34,323 | GRU-LRU Hybrid |
| GCC | 8 | 30,434 | 25,295 | 61,606 | 17,634 | 23,656 | 24,666 | 23,278 | GRU-LRU Hybrid |
| GCC | 16 | 20,799 | 17,658 | 46,180 | 12,122 | 17,557 | 17,304 | 16,642 | GRU-LRU Hybrid |
| GCC | 32 | 15,142 | 12,928 | 31,650 | 8,519 | 13,398 | 12,635 | 11,845 | GRU-LRU Hybrid |
| GCC | 64 | 10,781 | 9,117 | 19,468 | 5,870 | 9,471 | 9,130 | 8,258 | GRU-LRU Hybrid |
| SWIM | 4 | 63,909 | 53,101 | 56,691 | 41,172 | 48,524 | 47,617 | 49,010 | GRU-V2 |
| SWIM | 8 | 50,523 | 43,536 | 43,366 | 26,266 | 33,893 | 35,837 | 34,544 | Original GRU |
| SWIM | 16 | 33,217 | 26,576 | 30,973 | 12,116 | 22,106 | 23,564 | 18,630 | GRU-LRU Hybrid |
| SWIM | 32 | 12,676 | 7,504 | 18,802 | 4,412 | 10,129 | 10,753 | 7,008 | GRU-LRU Hybrid |
| SWIM | 64 | 4,548 | 3,167 | 8,429 | 2,088 | 4,668 | 5,663 | 3,163 | GRU-LRU Hybrid |

## Aggregate comparison

| Policy | Aggregate faults | Gap to OPT | Gap percentage |
|---|---:|---:|---:|
| OPT | 157,804 | 0 | 0.00% |
| GRU-LRU Hybrid | 206,701 | 48,897 | 30.99% |
| Original GRU | 218,191 | 60,387 | 38.27% |
| GRU-V2 | 222,433 | 64,629 | 40.96% |
| LRU | 235,290 | 77,486 | 49.10% |
| FIFO | 286,931 | 129,127 | 81.83% |
| LFU | 393,393 | 235,589 | 149.29% |

## Findings

- Original GRU beats FIFO in **9/10**, LRU in **6/10**, and LFU in **10/10** configurations.
- LRU beats Original GRU at GCC-32, GCC-64, SWIM-32, and SWIM-64. FIFO also narrowly beats Original GRU at SWIM-64. LFU never beats Original GRU.
- At 4/8/16 frames, learned reuse information is generally strongest. Original GRU beats all three traditional policies in all six workload/frame cases.
- At 32/64 frames, LRU becomes more competitive as GRU ranking ambiguity grows. The confidence-gated hybrid records the fewest causal faults in all four large-frame cases.
- GCC responds consistently to the hybrid, which wins all five GCC cases. SWIM is more workload-sensitive: GRU-V2 wins SWIM-4, Original GRU wins SWIM-8, and the hybrid wins SWIM-16/32/64.
- GRU-V2 wins only SWIM-4 among all best-causal comparisons and was already rejected because its ranking gains did not generalize.
- The hybrid has the lowest aggregate causal faults, but it remains rejected under its pre-registered experiment criteria because SWIM-4/8 regressions exceeded the permitted guardrail.

## Common eviction mistakes

Original-GRU diagnostics show short-range reuse being overestimated: pages predicted far away sometimes return within a few accesses. Candidate ambiguity rises with larger resident sets. V2 improves some rankings but transfers poorly to SWIM. The hybrid reduces many low-confidence errors by falling back to LRU, yet can still abandon useful GRU decisions on SWIM-4/8.

## Complementary traditional strengths

- **FIFO:** very low complexity and stable insertion-order behavior; useful as an educational baseline, though rarely competitive here.
- **LRU:** robust causal recency signal and the strongest traditional policy overall. It complements low-confidence GRU scores at larger frame counts.
- **LFU:** models long-term popularity, but cumulative frequency adapts slowly and performs worst in aggregate on these traces.

## Presentation recommendations

1. Present OPT as an unattainable oracle reference, never as an online competitor.
2. Present Original GRU as the accepted learned model because it is frozen, causal, and consistently validated.
3. Show V2 and the hybrid as controlled rejected experiments: they provide scientific evidence without replacing the accepted model.
4. Emphasize workload and frame-count dependence rather than claiming one universal winner.
5. Use the ten-row table to explain that strong aggregate performance is insufficient when pre-registered guardrails fail.
