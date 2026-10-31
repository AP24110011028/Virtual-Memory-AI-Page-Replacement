# Dataset Availability and Local Restoration

The GitHub staging repository intentionally excludes GCC/SWIM raw traces, processed page CSVs, feature/target CSVs, and training arrays. Redistribution permission was not documented in the original project metadata, so no public download link or permission claim is made.

Expected raw trace hashes:

| Local file | SHA-256 |
|---|---|
| `dataset/gcc.trace` | `7d2a87f2a12b3f6aae1e6164ae31e8dbe44f3e508e23e4be65f2723afb31fcb7` |
| `dataset/swim.trace` | `1202a223f9c6cf0f6499ab46212915573976adb9870857ce9f68301344a27a86` |

If you are authorized to use the traces, place verified copies at those paths. Processed files and training arrays must be restored from an authorized local copy or regenerated according to `DATASET_INSTRUCTIONS.md`. Regeneration can overwrite outputs; preserve frozen result tables separately.

Without restored data:

- Streamlit can start and render result-driven sections, but Live Simulator cannot load trace pages.
- checkpoint loading and data-independent unit tests work;
- preprocessing, retraining, full evaluation, data-diagnostics agents, and raw-trace integrity tests do not work;
- no claim of full standalone functionality is made.
