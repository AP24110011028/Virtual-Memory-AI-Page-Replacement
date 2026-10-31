# Stage 4 — Controlled GRU Feature Experiments

Date: 2026-10-30 (Asia/Kolkata)  
Project: Interactive Virtual Memory & AI-Based Page Replacement Simulator

## 1. Experimental objective and decision

Stage 4 is **complete**. E1, E2, and E3 were trained as isolated candidate
models, evaluated on chronological validation data, and processed by a
selection rule frozen before training. E3 was selected and checksummed before
one held-out evaluation.

E3 reduced held-out aggregate faults from **218,191 to 202,561**
(-15,630, **-7.16%**) and improved 8/10 configurations. It regressed on SWIM
at 4 frames by 123 faults (+0.25%). It did not beat OPT and is not claimed to
be universally superior. The Original GRU remains untouched and independently
reproducible; E3 is a successful experimental candidate, not an automatic
replacement of the accepted production model.

## 2. Contributions and scope

- Lakshmi's Stage 3 contribution: causal mean-reuse and working-set features,
  schema validation, redundancy analysis, and E0–E3 definitions.
- Poojitha's Stage 4 contribution: configurable candidate architecture,
  training pipeline, causal online policy, validation gate, checkpoint
  freezing, and benchmark evaluation.

No agent orchestration, dashboard, Phase 2 source, classical policy, dataset,
or historical result was modified.

## 3. Environment and resource decision

- macOS 26.6.2, Apple arm64
- Python 3.9.6; PyTorch 2.8.0; NumPy 2.0.2
- CUDA unavailable
- MPS built into PyTorch but unavailable at runtime
- Device: deterministic CPU, one PyTorch thread
- Free disk before training: 19.08 GiB
- System memory: not measured because optional `psutil` was unavailable
- Execution: candidates trained sequentially

Checkpoint A passed 12 original Stage 4 engineering tests. A 5,000-access
smoke build, one optimization batch, and safe checkpoint round-trip succeeded
for E1/E2/E3. An initial validation launch stopped before reading a trace
because candidate metadata contained a non-safe `TorchVersion` object. The
metadata was converted to a plain string, checkpoints were safely resaved from
their locally generated state dictionaries, and a regression test was added.
No retraining or partial validation result was used.

## 4. Dataset and split protection

Both processed workloads contain 1,000,000 references. Boundaries remained:

| Split | Source steps | Accesses/workload | Purpose |
|---|---:|---:|---|
| Train | 1–700000 | 700,000 | Parameter learning |
| Validation | 700001–850000 | 150,000 | Epoch and candidate selection |
| Test | 850001–1000000 | 150,000 | One frozen-candidate evaluation |

Stage 4 built only training and validation arrays before selection. The
manifest explicitly records `test_partition_read: false`. Histories reset for
each workload and partition. Master arrays contain 68,472 training examples and
17,128 validation examples, matching the accepted sampling design. Offline
next-use labels exist only in the builder/training arrays; the online policy
imports neither labels nor oracle helpers.

## 5. Configurations and architecture

| ID | Feature change | Event/query dimensions | Parameters | Change vs E0 |
|---|---|---:|---:|---:|
| E0 | Frozen Original GRU | 6 / 7 | 105,841 | 0 |
| E1 | Mean completed historical reuse | 7 / 8 | 105,985 | +144 |
| E2 | Redundant working-set indicator | 6 / 8 | 105,889 | +48 |
| E3 | Mean reuse + working-set indicator | 7 / 9 | 106,033 | +192 |

All models use an 8,192-bucket, 12-dimensional page embedding; one 32-unit GRU;
a 48-unit ReLU head; Softplus output; a 16-access sequence; and the accepted
100,000 horizon. E2's indicator is exactly `recent_window_frequency > 0` and
is interpreted as representation redundancy, not independent information.

## 6. Training protocol and metrics

Each candidate used seed 42, 12 epochs, batch size 256, AdamW learning rate
0.002, weight decay 0.0001, gradient clipping 1.0, and the accepted censored
Smooth L1 objective. The selected epoch minimizes combined GCC/SWIM validation
loss. All selected epoch 9.

| Candidate | Training seconds | Best validation loss | MAE | RMSE |
|---|---:|---:|---:|---:|
| E1 | 18.224 | 0.734371 | 1,578.25 | 6,834.56 |
| E2 | 18.063 | 0.825196 | 1,616.10 | 6,741.47 |
| E3 | 17.943 | 0.723678 | 1,503.55 | 6,604.56 |

MAE/RMSE use only uncensored observed targets. This is a single-seed controlled
experiment; training variability is a limitation.

## 7. Validation-only selection

The pre-registered eligibility rule required lower aggregate faults than E0,
at least 6/10 wins, and no individual regression above 1%. Lowest aggregate
faults breaks ties among eligible candidates.

| Configuration | GCC faults | SWIM faults | Aggregate | Change vs E0 | Wins | Eligible |
|---|---:|---:|---:|---:|---:|---|
| E0 Original | 95,631 | 116,897 | 212,528 | baseline | — | baseline |
| E1 Mean Reuse | 91,275 | 107,394 | 198,669 | -13,859 (-6.52%) | 10 | Yes |
| E2 Working Set | 93,133 | 119,202 | 212,335 | -193 (-0.09%) | 6 | No |
| E3 Combined | 91,158 | 107,176 | 198,334 | -14,194 (-6.68%) | 10 | Yes |

E2's worst validation regression was 45.97%, confirming that a redundant
binary transformation can materially destabilize ranking despite negligible
aggregate change. E3 beat E1 by 335 aggregate faults and was selected.

### Validation faults by workload and frame

| Dataset | Frames | E0 | E1 | E2 | E3 |
|---|---:|---:|---:|---:|---:|
| GCC | 4 | 33,297 | 32,402 | 33,432 | 32,424 |
| GCC | 8 | 22,943 | 22,180 | 22,747 | 22,164 |
| GCC | 16 | 17,163 | 16,027 | 16,159 | 16,082 |
| GCC | 32 | 13,209 | 12,004 | 12,102 | 11,996 |
| GCC | 64 | 9,019 | 8,662 | 8,693 | 8,492 |
| SWIM | 4 | 48,112 | 47,407 | 49,759 | 46,899 |
| SWIM | 8 | 32,960 | 31,441 | 32,278 | 31,782 |
| SWIM | 16 | 19,836 | 16,880 | 18,124 | 16,550 |
| SWIM | 32 | 11,075 | 7,823 | 11,868 | 8,130 |
| SWIM | 64 | 4,914 | 3,843 | 7,173 | 3,815 |

An independent second validation execution reproduced all 40 page-fault
counts and selected E3 again. Timing was excluded from equality checks.

## 8. Frozen checkpoint decision

E3 was frozen before test evaluation:

```text
models/phase4/gru_e3.pt
SHA-256: f018cb41a6bc4c2120337e648b36593855f32b23b0e80388748a5b01dd18fea3
```

The selection record is `results/phase4/candidate_selection.json`. No E1/E2
held-out evaluation was performed.

## 9. Held-out results

### Selected E3 versus Original GRU

| Dataset | Frames | Original GRU | E3 | E3 change | Winner |
|---|---:|---:|---:|---:|---|
| GCC | 4 | 34,789 | 33,582 | -1,207 | E3 |
| GCC | 8 | 23,656 | 22,674 | -982 | E3 |
| GCC | 16 | 17,557 | 16,564 | -993 | E3 |
| GCC | 32 | 13,398 | 12,045 | -1,353 | E3 |
| GCC | 64 | 9,471 | 8,424 | -1,047 | E3 |
| SWIM | 4 | 48,524 | 48,647 | +123 | Original GRU |
| SWIM | 8 | 33,893 | 32,705 | -1,188 | E3 |
| SWIM | 16 | 22,106 | 16,585 | -5,521 | E3 |
| SWIM | 32 | 10,129 | 7,684 | -2,445 | E3 |
| SWIM | 64 | 4,668 | 3,651 | -1,017 | E3 |

GCC aggregate improved from 98,871 to 93,289 (-5,582, -5.65%). SWIM improved
from 119,320 to 109,272 (-10,048, -8.42%). Combined improvement was 15,630
faults (7.16%). The SWIM-4 regression prevents a universal-superiority claim.

### Full held-out comparison

| Dataset | Frames | FIFO | LRU | LFU | OPT oracle | Original GRU | E3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GCC | 4 | 44,902 | 36,408 | 76,228 | 27,605 | 34,789 | 33,582 |
| GCC | 8 | 30,434 | 25,295 | 61,606 | 17,634 | 23,656 | 22,674 |
| GCC | 16 | 20,799 | 17,658 | 46,180 | 12,122 | 17,557 | 16,564 |
| GCC | 32 | 15,142 | 12,928 | 31,650 | 8,519 | 13,398 | 12,045 |
| GCC | 64 | 10,781 | 9,117 | 19,468 | 5,870 | 9,471 | 8,424 |
| SWIM | 4 | 63,909 | 53,101 | 56,691 | 41,172 | 48,524 | 48,647 |
| SWIM | 8 | 50,523 | 43,536 | 43,366 | 26,266 | 33,893 | 32,705 |
| SWIM | 16 | 33,217 | 26,576 | 30,973 | 12,116 | 22,106 | 16,585 |
| SWIM | 32 | 12,676 | 7,504 | 18,802 | 4,412 | 10,129 | 7,684 |
| SWIM | 64 | 4,548 | 3,167 | 8,429 | 2,088 | 4,668 | 3,651 |

OPT is an offline future-aware oracle and is not an online competitor. E3 uses
historical information only. E3 beats LRU in all GCC cases and SWIM at 4/8/16,
but LRU remains better on SWIM at 32/64.

The reproduced Original-GRU faults match the frozen benchmark values exactly,
which validates protocol compatibility.

## 10. Runtime overhead

Mean validation eviction-batch latency averaged across configurations:

| Configuration | Mean microseconds | Change vs E0 |
|---|---:|---:|
| E0 | 166.92 | baseline |
| E1 | 187.80 | +12.51% |
| E2 | 176.98 | +6.03% |
| E3 | 190.59 | +14.18% |

Held-out E3 averaged 190.62 µs versus 166.88 µs for Original GRU (+14.23%).
These are local CPU timings and vary with system load. Model size increased by
only 192 parameters, so feature construction and wider tensor operations—not
checkpoint storage—dominate the measured overhead.

## 11. Feature-ablation interpretation

- **E1:** Mean completed reuse supplies useful aggregate history beyond the
  last interval. It improved every validation configuration and was nearly as
  strong as E3.
- **E2:** The redundant indicator added no independent information. Its mixed
  outcome and large SWIM regressions show that representation changes can alter
  optimization without adding signal.
- **E3:** The best aggregate validation candidate and strong held-out result.
  Its small SWIM-4 regression and latency increase remain material trade-offs.
- **Workload/frame behavior:** Mean-reuse gains were especially large on SWIM
  at 16–64 frames. LRU still outperformed E3 on SWIM at 32/64, so the original
  larger-frame challenge is reduced but not eliminated universally.
- **Causality versus attribution:** The controlled architecture/budget supports
  a feature-ablation interpretation, but single-seed training means some change
  may still reflect optimization variability.

## 12. Tests and reproducibility

Complete command:

```text
python3 -m unittest discover -s src -p 'test*.py' -v
```

Result: **102 passed, 0 failed, 0 skipped**. Stage 3 had 89 tests; Stage 4 added
13. Tests cover schemas, dimensions, parity, deterministic preprocessing,
safe checkpoint loading, isolation, causal policy behavior, suffix invariance,
split boundaries, reproducible evaluation, metadata, table calculations, and
selection logic.

## 13. Scientific integrity

Before/after SHA-256 lists were identical for:

- Original GRU and GRU-V2 checkpoints;
- GCC/SWIM raw traces;
- GCC/SWIM processed CSVs;
- frozen Phase 2 comparison CSV;
- Stage 3 configuration and feature source;
- Stage 2 workflow engine and workflow store.

Original GRU remains:
`89a29a6c58c530e8026b97f92b7119030f8ccded440c224fe1e3786a3dd854fe`.

All new outputs are isolated under `src/phase4`, `dataset/phase4`,
`models/phase4`, `results/phase4`, and `reports/phase4`.

## 14. Limitations and recommendation

1. One seed was used; repeated-seed confidence intervals are not available.
2. MPS was unavailable, so all timings are CPU-specific.
3. System memory was not measured because `psutil` was absent.
4. E3 regressed on SWIM-4 and has about 14% greater inference latency.
5. E3 still trails LRU on SWIM at 32 and 64 frames.
6. Working-set membership is redundant and should not be presented as novel.

Recommendation: retain the Original GRU as the accepted production baseline
until the team explicitly approves promotion criteria. Present E3 as the
selected Stage 4 experimental model with a measured 7.16% aggregate held-out
fault reduction and disclosed regressions/overhead. Stage 5 may begin only as
a separate review/presentation/integration decision; no further tuning should
use this held-out result.
