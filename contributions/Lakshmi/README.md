# Lakshmi — Feature Engineering and Selection

GitHub account: `lakshmisree1408`

This branch contributes the existing Phase 3.5A feature-selection work associated with Lakshmi's assigned responsibility. Canonical code and evidence remain in their project locations:

- `src/phase3_5/`: training-only correlation, mutual-information, redundancy, and ranking analysis.
- `reports/phase3_5/`: methodology, findings, limitations, and faculty summary.
- `results/phase3_5/`: verified rankings, matrices, plots, redundancy evidence, and analysis manifest.

The shared `src/phase3/` causal feature definitions were already present in the initial integrated commit. Their explicit project attribution is documented in `reports/phase3/LAKSHMI_STAGE3_FEATURE_INTEGRATION.md`; they are not duplicated here.

## Scientific boundaries

- Inputs are historical/current causal features only.
- `next_use_distance` is used only as an offline supervised target.
- Phase 3.5A uses training data only; validation and held-out test arrays are not feature-selection inputs.
- Working-set membership is explicitly identified as redundant with positive recent-window frequency.
- No model is trained or promoted by this contribution.

See `RUN_INSTRUCTIONS.md`, `TEST_RESULTS.md`, `DATA_REQUIREMENTS.md`, and `SOURCE_MANIFEST.csv` in this folder. This contribution must be reviewed and merged through a pull request; it does not rewrite historical authorship.
