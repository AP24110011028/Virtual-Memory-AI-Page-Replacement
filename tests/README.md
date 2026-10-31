# Test Layout

Relevant tests remain beside their authoritative modules to preserve imports:

- Original GRU: `src/phase2/test_phase2.py` (requires locally restored Phase 2 data).
- E3 features/model/policy: `src/phase3/test_features.py`, `src/phase4/test_phase4.py`.
- Integration and checksums: `src/test_stage5_integration.py` (raw-trace assertions require local data).
- Agents/workflows: `src/test_agent_progress.py`, `src/test_workflow_context.py`, `src/test_workflow_store.py`, `src/test_workflow_engine.py`, `src/test_workflow_dashboard.py`.
- Shared simulator dependencies: `src/test_baselines.py`, `src/test_walkthrough.py`.

The GitHub preparation report records the exact data-independent scope executed in this reduced repository.
