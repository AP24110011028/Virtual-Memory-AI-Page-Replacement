# Data Requirements

The package intentionally excludes:

- `gcc.trace` and `swim.trace`;
- processed trace CSVs;
- `dataset/phase4/master_train.npz`;
- validation and held-out arrays;
- model checkpoints.

Phase 3 causal feature extraction and its unit tests require no trace files. Phase 3.5A analysis requires only the authorized training array `dataset/phase4/master_train.npz`. Validation and held-out arrays must not be used for feature selection.

Restore authorized data locally only. Do not commit it to GitHub unless redistribution rights are documented.
