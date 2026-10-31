# Checkpoint A — Stage 4 Engineering Readiness

Date: 2026-10-30 (Asia/Kolkata)

Status: **PASS**

## Environment

- macOS 26.6.2, Apple arm64
- Python 3.9.6
- PyTorch 2.8.0
- NumPy 2.0.2
- CUDA: unavailable
- MPS: PyTorch build support present, runtime device unavailable
- Selected device: CPU, one PyTorch thread, deterministic algorithms
- Free storage before execution: 19.08 GiB
- System-memory measurement: unavailable because optional `psutil` is not installed

CPU is selected for compatibility with the accepted experiment and deterministic
behavior. No dependency was installed.

## Engineering checks

- E0/E1/E2/E3 schema dimensions and ordering: PASS.
- Causal Phase 3 history and prefix invariance: PASS.
- Train/inference shape parity: PASS.
- Candidate-specific model dimensions: PASS.
- Checkpoint isolation under `models/phase4/`: PASS.
- Temporary checkpoint save/load: PASS.
- Online policy selects maximum predicted-distance score: PASS.
- Policy source has no target/oracle dependency: PASS.
- Chronological boundaries 0–700000, 700000–850000, 850000–1000000: PASS.
- Stage 4 module tests: 12 passed, 0 failed.
- Original checkpoint hash before experiment: PASS.

## Smoke test

A synthetic 5,000-access, 300-query master build produced 898 candidate
examples in 0.034 seconds. One 256-example optimization batch and checkpoint
round-trip succeeded for every candidate.

| Candidate | Event/query dimensions | Parameters | Checkpoint size |
|---|---:|---:|---:|
| E1 | 7 / 8 | 105,985 | 427,386 bytes |
| E2 | 6 / 8 | 105,889 | 427,002 bytes |
| E3 | 7 / 9 | 106,033 | 427,578 bytes |

The accepted E0 model has 105,841 parameters. The candidates therefore add
144, 48, and 192 parameters respectively. Expected full candidate checkpoints
remain below 0.5 MiB each. Sequential execution avoids concurrent-memory risk.

## Pre-registered selection rule

A candidate is eligible only if, on validation data:

1. aggregate page faults across both workloads and all five frame sizes are
   lower than E0;
2. it wins at least 6 of 10 configurations; and
3. its worst individual relative regression is no greater than 1%.

Among eligible candidates, choose the lowest aggregate faults. If none is
eligible, retain E0 and do not evaluate candidate checkpoints on held-out test.

## Decision

Checkpoint A passes. Full E1/E2/E3 training and validation may proceed
sequentially. The test partition remains sealed until the selection rule is
applied and a candidate checkpoint is frozen.
