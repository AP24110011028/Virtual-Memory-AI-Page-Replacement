# Stage 2 — Automatic Eight-Agent Orchestration and Communication

Date: 2026-10-30 (Asia/Kolkata)  
Project: Interactive Virtual Memory & AI-Based Page Replacement Analysis Simulator  
Classification: deterministic Python task-agent orchestration; not autonomous LLM reasoning

## Executive decision

Stage 2 is **COMPLETE**. A single command launched a new workflow in which all eight deterministic agents performed their existing role-specific work, produced immutable workflow-scoped evidence, received checksum-verified upstream artifacts, recorded consumption receipts, and reached a persisted PASS decision without a manual command between tasks.

Successful workflow: `stage2-orchestration-20261030-002`  
Result: **PASS — 8/8 tasks**  
Messages: **41**  
Immutable output artifacts: **30**  
Upstream artifact consumptions recorded: **35** across eight receipts  
Project tests: **77 passed, 0 failed**

Controlled recovery workflow: `stage2-recovery-20261030-001` — **PASS**, with a persisted interrupted task recovered on attempt 2.

## 1. Stage 1 gaps addressed

| Stage 1 gap | Stage 2 implementation | Result |
|---|---|---|
| Downstream input configurations did not contain upstream evidence | The engine now resolves dependency outputs and persists typed `upstream_evidence` before dispatch. | PASS |
| Messages did not prove consumption | Every workflow agent reads a generated context manifest, verifies required paths and SHA-256 values, and writes a consumption receipt. | PASS |
| Stable report paths could be overwritten | The adapter copies accepted outputs into `reports/phase3/workflows/<workflow-id>/artifacts/<task-key>/`. | PASS |
| Handoffs lacked useful artifact references | `TASK_HANDOFF` now contains artifact references, hashes, dependency metadata, and artifact count. | PASS |
| Missing/tampered input behavior was untested | New tests prove required missing or checksum-mismatched evidence fails closed. | PASS |
| Downstream completion depended only on status | Required dependencies must have resolvable evidence; the consuming process validates it before role work begins. | PASS |

The existing scheduling, structured schema, SQLite persistence, retries, blocking, interruption recovery, duplicate protection, and dashboard launch/query paths were preserved.

## 2. Files changed

- `agents/workflow_context.py` — new validated evidence-consumption and receipt layer.
- `agents/workflow_engine.py` — resolves upstream evidence, persists task inputs, and attaches artifacts to handoffs.
- `agents/workflow_store.py` — adds transactional task-input configuration persistence.
- `agents/agent_adapter.py` — writes per-task context manifests and immutable evidence snapshots.
- `agents/development_common.py` — makes the six development agents consume workflow context.
- `agents/data_diagnostics/run.py` — consumes and records workflow context.
- `agents/test_evaluation/run.py` — consumes and records workflow context.
- `src/test_workflow_context.py` — tests valid, missing, tampered, and standalone contexts.
- `reports/phase3/STAGE2_AUTOMATIC_ORCHESTRATION_REPORT.md` — this report.

No algorithm, dashboard, dataset, model checkpoint, frozen benchmark, or experimental result file was edited.

## 3. Eight-agent responsibility matrix

| Agent | Meaningful responsibility | Workflow evidence |
|---|---|---|
| CODE_GENERATION_AGENT | Generates a controlled policy contract in isolated staging; compiles and inspects it without overwriting production policies. | Generation report, execution JSON, consumption receipt. |
| IMPLEMENTATION_AGENT | Checks module existence, AST/import compatibility, walkthrough/GRU APIs, frontend/backend wiring, and result linkage. | Integration report, execution JSON, receipt citing codegen and available data evidence. |
| DEBUGGING_AGENT | Compiles project sources, inspects archived tests, and scans error-handling patterns without applying fixes. | Diagnostic report, execution JSON, receipt citing implementation/frontend evidence. |
| TESTING_AGENT | Runs the complete functional and regression test suite. | Report, full log, execution JSON, receipt citing backend/debug evidence. |
| FRONTEND_AGENT | Performs static validation of Streamlit navigation, controls, selectors, responsive rules, and GRU integration. | Frontend report, component inventory, execution JSON, receipt. |
| BACKEND_AGENT | Executes deterministic policy examples, checks state arithmetic/interfaces, loads Original GRU, and verifies causal boundaries. | Backend report, validation JSON, execution JSON, receipt citing data and implementation evidence. |
| DATA_DIAGNOSTICS_AGENT | Verifies trace hashes, preprocessing, model identity, and scientific input readiness. | Integrity JSON, diagnostic summary, eviction examples, receipt. |
| TEST_EVALUATION_AGENT | Independently reruns tests and verifies checkpoint, frozen metrics, equal partitions, arithmetic, and OPT oracle constraints. | Integrity JSON, test log, comparison CSV, summary, receipt citing data/testing evidence. |

## 4. Final dependency graph

The existing non-linear graph was preserved:

```text
CODE_GENERATION ──required──► IMPLEMENTATION ──required──► FRONTEND
                                      │                     │ optional
                                      ├──required──► BACKEND │
                                      └──required──► DEBUGGING ◄────────┘

DATA_DIAGNOSTICS ──optional──► IMPLEMENTATION
DATA_DIAGNOSTICS ──required──► BACKEND ──required──► TESTING
DEBUGGING ─────────optional────────────────────────► TESTING
DATA_DIAGNOSTICS ──required────────────────────────► TEST_EVALUATION
TESTING ───────────required────────────────────────► TEST_EVALUATION
```

Independent ready tasks are selected automatically. Execution remains sequential; parallel dispatch was optional and was not introduced.

## 5. Communication architecture

1. One trigger creates the workflow, eight tasks, dependencies, and eight `TASK_REQUEST` messages.
2. The coordinator detects dependency-ready tasks and resolves predecessor output summaries.
3. Each referenced artifact is attached to `TASK_HANDOFF` with its relative path and SHA-256.
4. The resolved input configuration is persisted in SQLite before dispatch.
5. The adapter creates a task-specific context manifest and launches only the allowlisted agent script.
6. The agent validates every required artifact path, existence, project-root boundary, and checksum.
7. The agent writes a receipt identifying exactly which predecessor artifacts it consumed.
8. The adapter snapshots all accepted outputs and the receipt into an immutable workflow directory.
9. `EVIDENCE_READY` and `TASK_COMPLETED` point to those immutable paths.
10. The coordinator automatically schedules the next eligible tasks and persists the final decision.

All communication is coordinator-mediated. This is evidence-carrying deterministic orchestration, not peer-to-peer reasoning or autonomous LLM collaboration.

## 6. End-to-end execution evidence

Command:

```text
python3 agents/workflow_engine.py full --workflow-id stage2-orchestration-20261030-002
```

- Workflow status: **PASS**
- Agents scheduled and executed: **8/8**
- Task states: **8 PASS, 0 FAIL, 0 SKIPPED**
- Attempts: one per task
- Messages: **41**
  - 8 `TASK_REQUEST`
  - 8 `TASK_HANDOFF`
  - 8 `TASK_ACCEPTED`
  - 8 `EVIDENCE_READY`
  - 8 `TASK_COMPLETED`
  - 1 `WORKFLOW_DECISION`
- Immutable produced artifacts: **30**
- Artifact references carried by handoffs: **35**
- Consumption receipts: **8**
- Consumed artifacts recorded by receipts: **35**
- SQLite integrity: **ok**

Receipt counts by task:

| Task | Upstream artifacts validated and consumed |
|---|---:|
| data_integrity | 0 |
| staged_contract | 0 |
| integration_audit | 7 |
| frontend_audit | 3 |
| backend_audit | 7 |
| diagnostics | 3 |
| functional_tests | 7 |
| scientific_evaluation | 8 |

Root tasks correctly consume no predecessor artifacts. Every dependent task has a workflow-specific receipt.

## 7. Failure, retry, blocking, and recovery verification

An initial Stage 2 execution, `stage2-orchestration-20261030-001`, exposed a real integration defect: workflow receipts did not include a `mode` field expected by the shared development-agent report path. The code-generation task failed and was **not** marked successful. Six required descendants were safely marked SKIPPED, six `TASK_BLOCKED` messages were persisted, and the workflow ended FAIL. The defect was corrected, the context tests rerun, and a new workflow ID was used; history was not overwritten.

Automated coverage:

- Successful workflow and dependency order: PASS.
- Single/non-retryable agent failure and descendant blocking: PASS.
- Retryable failure and bounded retry success: PASS.
- Retry exhaustion: PASS.
- Optional-dependency failure continuation: PASS.
- Interrupted `RUNNING` task recovery: PASS.
- Duplicate task/message/execution prevention: PASS.
- Missing required handoff artifact: PASS (fails closed).
- Tampered/checksum-mismatched handoff artifact: PASS (fails closed).
- SQLite persistence and migration preservation: PASS.
- Dashboard query/status consistency: PASS.

### Persisted interrupted-workflow recovery demonstration

A separate workflow, `stage2-recovery-20261030-001`, was created to demonstrate the production recovery path rather than relying only on a unit test. The Data Diagnostics task was deliberately persisted in `RUNNING` with `attempt_count=1`, no completed subprocess, and a controlled-interruption error marker. Calling the normal workflow engine then:

1. detected the persisted interrupted task;
2. moved it to `RETRY_WAIT` because its two-attempt limit was not exhausted;
3. emitted persisted `RETRY_REQUEST` message `msg-272ea0c3-7c0c-46da-bf7c-f6a951c02ebe` with reason `workflow recovery` and `next_attempt=2`;
4. redispatched Data Diagnostics, which completed PASS on attempt 2;
5. automatically ran the other seven agents once each; and
6. emitted final PASS decision `msg-216f2eec-9d8e-4ce3-be0c-25379b0200de`.

Recovery result: **8 PASS, 0 FAIL, 0 SKIPPED; 42 messages**. SQLite integrity remained `ok`, and protected before/after hashes were identical. This is controlled recovery evidence, not a claim that the system can repair arbitrary agent logic.

Retries repeat the same deterministic command; unsupported failures may still require a human correction. No adaptive remediation is claimed.

## 8. Test results

Focused orchestration command:

```text
python3 -m unittest -v src.test_workflow_context src.test_workflow_store src.test_workflow_engine src.test_workflow_dashboard
```

Result: **26 passed, 0 failed**.

Full project command:

```text
python3 -m unittest discover -s src -p 'test*.py' -v
```

Result: **77 passed, 0 failed**.

Within the successful workflow, TESTING_AGENT and TEST_EVALUATION_AGENT each independently ran the same 77-test suite and each reported PASS. These are two executions, not 154 unique tests.

### Reconciliation of the reported 73 and 74 counts

The available evidence supports the following chronology:

| Evidence | Discovered tests | Finding |
|---|---:|---|
| Stage 1 workflow logs | 73 | Explicitly record `Ran 73 tests`. |
| Existing complete distribution ZIP (`COA_Team_Project.zip`) | 73 | Its archived `agent_4_testing.log` explicitly records `Ran 73 tests in 1.489s`; it contains nine pre-Stage-2 test modules. |
| Current Stage 2 source tree | 77 | The same 73 tests plus four new tests in `src/test_workflow_context.py`. |
| Earlier statement of 74 | Not reproducible | No accessible packaging report, test log, JSON, Markdown, or ZIP evidence records a 74-test unittest run. |

Therefore, the defensible counts are **73 before Stage 2** and **77 after adding four evidence-handoff tests**. The earlier 74 figure cannot be scientifically accepted as a unittest count from the available artifacts. It may have combined a separate packaging/archive validation with 73 regression tests, but that explanation is only a possibility and is not asserted as fact. Final acceptance uses the reproducible 77-test discovery result.

## 9. Dashboard integration

The existing Agent Monitoring & Progress section was preserved. It already reads the same SQLite database and supports:

- all eight responsibilities and execution states;
- safe allowlisted workflow launch with duplicate-active-workflow prevention;
- dependency graph and structured communication timeline;
- PASS, FAIL, SKIPPED, retry, and blocked evidence;
- task attempts, errors, generated artifact paths, and final workflow decision.

The dashboard query and launch protections passed automated tests. The new handoff artifact references and immutable paths use the existing display path without a dashboard source change. This Stage 2 run verified the data/query integration, but did not claim a new manual browser visual inspection.

## 10. Scientific integrity

Before/after SHA-256 lists were byte-for-byte identical:

| Protected artifact | SHA-256 | Status |
|---|---|---|
| `models/gru_reuse.pt` | `89a29a6c58c530e8026b97f92b7119030f8ccded440c224fe1e3786a3dd854fe` | UNCHANGED |
| `models/gru_reuse_v2.pt` | `0b04ba9bf1fc98445d59b05280e6fac2f26334772e4c147f7a58128484066617` | UNCHANGED |
| `dataset/gcc.trace` | `7d2a87f2a12b3f6aae1e6164ae31e8dbe44f3e508e23e4be65f2723afb31fcb7` | UNCHANGED |
| `dataset/swim.trace` | `1202a223f9c6cf0f6499ab46212915573976adb9870857ce9f68301344a27a86` | UNCHANGED |
| `results/phase2/ai_comparison.csv` | `2fb93cbd02ff00e897f7fc2f1e91001fe05fed14c1b55595ea462baba4e0aeb5` | UNCHANGED |
| `baseline_snapshot/model_integrity.txt` | `c3b8b1ccb9a0d74328b83379d6e3cca5a306140d6736c135bee3325c0e15d08b` | UNCHANGED |

No GRU was retrained. FIFO, LRU, LFU, OPT, GRU inference, datasets, frozen results, V2 evidence, hybrid evidence, and unrelated Phase 3 contributions were not modified.

## 11. Remaining limitations

1. Ready tasks execute sequentially; independent branches are not parallelized.
2. Agents consume and verify predecessor evidence, but their role logic remains predefined rather than semantically adaptive.
3. The coordinator validates path/existence/hash, while detailed schema validation remains the responsibility of each role script.
4. Retry repeats the same command and cannot repair arbitrary defects.
5. Streamlit workflow launch is synchronous rather than background-worker based.
6. Dashboard data integration is tested; a new rendered-browser inspection was not part of this implementation run.
7. The agents remain deterministic Python workflows and must not be described as autonomous LLM agents.

## 12. Acceptance and Stage 4 readiness

All Stage 2 acceptance criteria are supported by persisted evidence and tests: one-trigger execution, eight meaningful agents, automatic structured handoffs, verified downstream consumption, safe failure handling, accurate SQLite state, dashboard data integration, passing regressions, and unchanged scientific artifacts.

The orchestration system is **ready to support a separately approved Stage 4 GRU experiment from an execution and evidence-provenance perspective**. This does not approve a scientific design, model retraining, feature integration, or test-set selection. No Stage 4 work was started.
