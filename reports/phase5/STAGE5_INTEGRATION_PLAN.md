# Stage 5 Integration Plan

1. Preserve and re-hash the Original GRU, E1/E2/E3 checkpoints, GCC/SWIM traces, frozen Phase 2 benchmark, Stage 3 feature definitions, and Stage 4 result tables.
2. Extend the existing walkthrough with the stable internal identifier `GRU-E3`, delegating only that policy to the frozen `Phase4GRUAI` implementation and leaving `GRU-AI` unchanged.
3. Add cached E3 checkpoint/result loaders to the existing nine-section Streamlit application. Keep Original GRU as the default and label E3 experimental everywhere.
4. Present validation selection and held-out evaluation in distinct dashboard panels, sourced from verified Stage 4 CSV/JSON files rather than hard-coded simulation results.
5. Add deterministic integration, schema, integrity, switching, missing-checkpoint, and leakage-boundary tests.
6. Run syntax checks, the full regression suite, Streamlit startup/browser checks, and a new eight-agent workflow execution.
7. Compare protected-artifact hashes with the pre-integration snapshot and publish the final report and manifest.

No model training, checkpoint modification, dataset modification, test-set tuning, or orchestration redesign is authorized by this plan.
