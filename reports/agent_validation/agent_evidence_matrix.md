# Agent Evidence Matrix

## Summary matrix

| # | Proposed name | Primary repository evidence | Classification | Current status | Validation evidence | Main limitation |
|---:|---|---|---|---|---|---|
| 1 | Code Generation Agent | `src/policies.py`, `src/phase2/`, `src/phase_v2/`, `src/phase_hybrid/` | B/C | Role evidenced; no custom agent | Unit and experiment tests | No independent runner or provenance history |
| 2 | Implementation Agent | `src/pipeline.py`, `src/walkthrough.py`, `app/streamlit_app.py` | B/C | Role evidenced; no custom agent | Walkthrough tests and operational dashboard | Integration logic embedded in ordinary modules |
| 3 | Debugging Agent | `src/test_walkthrough.py`, `reports/frontend_audit.md`, diagnostic reports | B/C | Role evidenced; no custom agent | Regression suite and archived integrity reports | No issue/Git history to reconstruct fixes |
| 4 | Testing Agent | `src/test_baselines.py`, `src/phase2/test_phase2.py`, other `test_*.py` files | C/D | Separate agent absent; test modules exist | Latest comprehensive log: 40 passing tests | Tests are scripts, not agents; overlaps Agent 8 |
| 5 | Frontend Development Agent | `app/streamlit_app.py`, `.streamlit/config.toml`, frontend audit | B/C | Role evidenced; no custom agent | State tests, local startup history, audit | No independent visual-QA runner |
| 6 | Backend Development Agent | `src/preprocessing.py`, `src/policies.py`, `src/phase2/`, `src/walkthrough.py` | B/C | Role evidenced; no custom agent | Baseline, leakage, walkthrough, model tests | Ordinary modules lack agent contract |
| 7 | DATA_DIAGNOSTICS_AGENT | `agents/data_diagnostics/{README.md,instructions.md,run.py,comprehensive.py}` | A | Implemented deterministic custom workflow | Trace/model integrity and diagnostic reports | Not autonomous; relies on existing artifacts |
| 8 | TEST_EVALUATION_AGENT | `agents/test_evaluation/{README.md,instructions.md,run.py,comprehensive.py}` | A | Implemented deterministic custom workflow | 40-test comprehensive validation and integrity checks | Does not rerun every expensive evaluation by default |
| — | Coordinator | `agents/coordinator.py` | D | Implemented orchestration script | Fail-fast subprocess exit propagation | Sequential launcher, not an intelligent agent |

## Evidence by artifact family

| Artifact family | What it proves | What it does not prove |
|---|---|---|
| Traditional-policy and preprocessing modules | Backend/code-generation responsibilities were completed | Identity of a separate generating agent |
| Phase-2 GRU modules and checkpoint loaders | GRU engineering and causal-inference integration exist | Complete training provenance or conversation history |
| Streamlit application | Frontend and end-to-end implementation roles exist | A separately invokable frontend agent |
| Unit/regression tests | Testing activity and executable correctness checks exist | An autonomous Testing Agent |
| Diagnostic/evaluation agent runners | Two independently invokable, isolated custom workflows exist | Persistent autonomy or LLM-based reasoning |
| Reports and integrity JSON | Reproducible outputs, checksums, row counts, test counts, and validation conclusions | Original authorship without Git or signed provenance |
| Missing `.git` directory | Git history cannot be inspected | That no version control ever existed elsewhere |
| Current Codex session | At least one external AI coding environment participated | Exact historical count of AI agents, sessions, or models |

## Confirmed validation facts

- Two custom workflow implementations exist and write to separate report directories.
- One coordinator invokes either workflow independently or both sequentially.
- Latest comprehensive evaluation evidence reports **40/40 tests passing**.
- Earlier Test Evaluation output reports **35/35 tests passing**, reflecting an earlier suite before hybrid/comprehensive additions.
- Original GRU SHA-256 is recorded and verified as `89a29a6c58c530e8026b97f92b7119030f8ccded440c224fe1e3786a3dd854fe`.
- The Original GRU loads with **105,841 parameters** in both custom workflows.
- Full data diagnostics checked **1,000,000 processed rows per trace**.
- Comprehensive evaluation covers **seven policies**, **two datasets**, **five frame counts**, and **70 result rows**.
- Existing integrity output records no protected-artifact changes during agent execution.

## Classification conclusions

- **A:** Agents 7 and 8 only.
- **B:** Roles 1, 2, 3, 5, and 6 are evidenced as work performed through the external AI-assisted development process; role 4 was also part of that process, but its concrete repository implementation is chiefly ordinary test code.
- **C:** Agents 1 through 6 have not been implemented as independently invokable custom agents.
- **D:** Test modules, project runners, source modules, and `agents/coordinator.py` are scripts/modules, not additional agents.
