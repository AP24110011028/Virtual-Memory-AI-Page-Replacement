# Sudha — Algorithms & Evaluation Contribution Package

This package contains the actual classical page-replacement and baseline evaluation implementation selected for Sudha's assigned responsibility. It is reviewable and testable without the large traces; full benchmark regeneration requires verified `gcc.trace` and `swim.trace` from the complete repository.

## Included implementation

- `src/policies.py`: FIFO, LRU, LFU, OPT, comparison and rate calculations.
- `src/preprocessing.py`: strict trace parsing and 4 KB page conversion.
- `src/pipeline.py`: preprocessing and multi-policy evaluation pipeline.
- `app/run.py`: project wrapper for the baseline pipeline.
- `src/test_baselines.py`: deterministic and exhaustive correctness tests.
- `results/`: existing verified classical results and preprocessing metadata.

Run tests:

```bash
python3 -m unittest src.test_baselines -v
```

These modules use only the Python standard library.

