# Stage 3 integration instructions

This package is an additive, review-only feature preparation. It must not
replace `src/phase2/`, any checkpoint, dataset, result, dashboard, or agent.

## Review and integration

1. Verify every package hash against `MANIFEST.json`.
2. Confirm the target project contains the accepted Phase 2 schema in
   `src/phase2/features.py` and uses sequence length 16, window 64, horizon
   100000, and 8192 embedding buckets.
3. Copy `src/phase3/` into the target project's `src/` tree.
4. Copy the experiment metadata and plan into `experiments/`.
5. Copy the Stage 3 reports into `reports/phase3/`.
6. Run `python3 -m unittest -v src.phase3.test_features`.
7. Run `python3 -m unittest discover -s src -p 'test*.py' -v`.
8. Verify `models/gru_reuse.pt` still has SHA-256
   `89a29a6c58c530e8026b97f92b7119030f8ccded440c224fe1e3786a3dd854fe`.

No Phase 2 patch is required. E0 imports and checks the frozen Phase 2 schema;
E1–E3 are separate schemas. The Stage 4 builder/model/trainer/policy described
in the experiment plan does not exist yet and must be implemented separately
without editing the accepted Phase 2 pipeline.
