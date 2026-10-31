# Poojitha — Contribution Scope and Evidence

This document separates assigned responsibility from verified historical evidence. The source directory had no Git history, so file presence alone does not prove individual authorship.

## Verified historical contribution

Existing project documentation explicitly attributes the following Stage 4 work to Poojitha:

- configurable GRU candidate architecture;
- controlled candidate training pipeline;
- causal online candidate policy;
- validation-only model-selection gate;
- checkpoint freezing and benchmark evaluation.

Evidence:

- [`reports/phase4/STAGE4_GRU_FEATURE_EXPERIMENTS.md`](reports/phase4/STAGE4_GRU_FEATURE_EXPERIMENTS.md)
- [`src/phase4/`](src/phase4/)
- [`models/phase4/`](models/phase4/)
- [`results/phase4/`](results/phase4/)

This repository does not create retroactive Git commits or claim that every included file was originally authored by Poojitha.

## Assigned responsibilities

- Original GRU integration, training, inference, and evaluation.
- Enhanced GRU E3 candidate training, inference, selection, and scientific evaluation.
- Eight deterministic Python task agents and their orchestration.
- Backend integration across models, results, agents, and dashboard loaders.
- Scientific integrity, reproducibility, and integration testing.

Authoritative areas:

| Area | Source and evidence |
|---|---|
| Original GRU | `src/phase2/`, `models/gru_reuse.pt`, `results/phase2/`, `baseline_snapshot/` |
| Enhanced E3 | `src/phase4/`, `models/phase4/`, `results/phase4/`, `reports/phase4/` |
| Eight-agent system | `agents/`, `reports/agent_validation/`, `reports/phase3/workflows/` |
| Backend integration | `src/phase2/policy.py`, `src/phase4/policy.py`, `agents/agent_adapter.py`, `app/streamlit_app.py` |
| Testing | Phase-local tests plus workflow, progress, and Stage 5 integration tests under `src/` |

## Shared dependencies—not claimed as individual authorship

- `src/policies.py`: shared FIFO/LRU/LFU/OPT engine required by evaluation and the dashboard.
- `src/walkthrough.py`: shared simulator state engine required for live GRU demonstration.
- `src/preprocessing.py` and `src/pipeline.py`: shared trace-processing interfaces.
- `src/phase3/`: Lakshmi-attributed causal feature definitions required by E3.
- `app/streamlit_app.py`: shared frontend needed to demonstrate integrated Original GRU/E3 and agent evidence.
- `results_hybrid/`: verified shared result dependency loaded by the existing dashboard.

See [`SHARED_DEPENDENCIES.md`](SHARED_DEPENDENCIES.md) for why each is retained.

## Teammate contribution boundary

The shared repository contains empty contribution placeholders for Lakshmi, Sowmika, Sudha, and Sanjana, but this preparation step does not populate or claim their independent deliverables. Shared files remain in canonical project locations only where the integrated application requires them. Standalone backups, duplicate distributions, and superseded experimental source variants are excluded.

## Pending tasks and future deliverables

- Establish genuine Git history using Poojitha's own account.
- Confirm raw GCC/SWIM redistribution terms before publishing any trace.
- Restore approved local datasets for full Live Simulator and data-dependent test execution.
- Add CI after Git initialization, with data-independent and data-dependent scopes clearly separated.
- Record future contributions through reviewed pull requests and update this evidence index.

## How to document future work

For each contribution, record the branch, genuine commit, pull request, files changed, exact tests, model/result hash impact, and whether the change is individual or shared. Do not infer authorship from copied files.
