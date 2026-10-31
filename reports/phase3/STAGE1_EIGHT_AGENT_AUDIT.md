# Stage 1 — Eight-Agent Autonomous Workflow Audit

Date: 2026-10-30 (Asia/Kolkata)  
Project: Interactive Virtual Memory & AI-Based Page Replacement Analysis Simulator  
Classification: audit and verification only

## Executive conclusion

The project contains **eight real, separately implemented deterministic Python task agents** and a separate dependency-aware workflow engine. They are not autonomous LLM agents and are not represented as such. A single CLI trigger created and completed a new full workflow containing all eight agents:

```text
python3 agents/workflow_engine.py full --workflow-id stage1-audit-20261030-001
```

The workflow finished **PASS** with 8/8 tasks passing, one attempt per task, no blocked task, no retry, 41 new structured messages, 8 recorded handoffs, 22 evidence references, 8 graph nodes, and 11 dependency edges. SQLite contained a recorded handoff for every edge reported by the dashboard graph query.

The system is autonomous after the initial workflow trigger in the limited and accurate sense of **deterministic orchestration**: the coordinator schedules subprocesses, observes completion, advances dependencies, records messages, retries eligible failures, blocks unsafe descendants, and writes a final decision without a human command between agents. It is not adaptive AI autonomy. In particular, upstream artifact contents are not passed as semantic inputs to downstream agents; communication is coordinator-mediated state, dependency metadata, and evidence paths.

## 1. Eight-agent responsibility matrix

All successful agents received one `TASK_REQUEST` at creation and one `TASK_HANDOFF` when ready. Each then sent `TASK_ACCEPTED`, `EVIDENCE_READY`, and `TASK_COMPLETED` to the coordinator. No direct peer-to-peer agent message is implemented; the coordinator is the message hub.

| # | Agent | Exact responsibility and real work | Inputs | Outputs/evidence | Dependencies in full graph | Manual intervention after trigger |
|---:|---|---|---|---|---|---|
| 1 | CODE_GENERATION_AGENT (`codegen`) | Discovers the existing policy API, generates a policy contract only in isolated staging, compiles it, and checks its AST and non-overwrite boundary. | `src/policies.py`, protected-file snapshot, staging configuration. | `agents/code_generation/staging/generated_policy_contract.py`; `agent_1_code_generation.md`; `codegen_execution.json`. | None. | No. |
| 2 | IMPLEMENTATION_AGENT (`implementation`) | Audits preprocessing, policies, walkthrough state, GRU model/policy, results wiring, and frontend/backend integration. | Source modules, checkpoint loader/policy source, dashboard source, verified result paths. | `agent_2_implementation.md`; `implementation_execution.json`. | Required: codegen. Optional: data diagnostics. | No. |
| 3 | DEBUGGING_AGENT (`debugging`) | Compiles project Python sources, checks archived test evidence, scans for silent broad exception handling, and reports diagnostics without applying fixes. | Python sources, latest archived test log, protected snapshot. | `agent_3_debugging.md`; `debugging_execution.json`. | Required: implementation. Optional: frontend. | No. |
| 4 | TESTING_AGENT (`testing`) | Runs functional regression tests covering baselines, causality, walkthrough controls, agent tracking, V2 safety, hybrid behavior, and workflow components. | Existing unittest suite and project modules. | `agent_4_testing.md`; `agent_4_testing.log`; `testing_execution.json`. | Required: backend. Optional: debugging. Maximum 2 attempts. | No. |
| 5 | FRONTEND_AGENT (`frontend`) | Performs static Streamlit syntax, navigation, selector, control, responsive-CSS, verified-algorithm, and real-GRU-integration checks. | `app/streamlit_app.py`, linked backend APIs, protected snapshot. | `agent_5_frontend.md`; `frontend_component_inventory.json`; `frontend_execution.json`. | Required: implementation. | No. |
| 6 | BACKEND_AGENT (`backend`) | Executes FIFO/LRU/LFU/OPT on deterministic examples, validates state arithmetic and interfaces, loads Original GRU, and scans causal boundaries. | Policies, walkthrough engine, GRU checkpoint/model/policy source. | `agent_6_backend.md`; `backend_validation.json`; `backend_execution.json`. | Required: implementation and data diagnostics. | No. |
| 7 | DATA_DIAGNOSTICS_AGENT (`data`) | Hashes GCC/SWIM and Original GRU, validates processed records, loads the model, reviews causal diagnostics, and emits readable eviction evidence. | Raw/processed traces, source manifests, Original GRU, archived diagnostics. | `reports/data_diagnostics/integrity.json`; `diagnostic_summary.md`; `eviction_examples.md`. | None. Maximum 2 attempts. | No. |
| 8 | TEST_EVALUATION_AGENT (`test`) | Runs the regression suite again as an independent scientific gate, verifies checkpoint identity, frozen metrics, arithmetic, equal partitions, OPT-oracle constraints, and protected integrity. | Tests, accepted checkpoint, baseline snapshot, Phase 2 comparison CSV. | `reports/test_evaluation/integrity.json`; `tests.log`; `performance_comparison.csv`; `summary.md`. | Required: testing and data diagnostics. | No. |

### Actual messages sent and received

For each agent in the successful Stage 1 workflow:

- Received from coordinator: `TASK_REQUEST`, then `TASK_HANDOFF` after dependency satisfaction.
- Sent to coordinator: `TASK_ACCEPTED`, `EVIDENCE_READY`, `TASK_COMPLETED`.
- Workflow-level decision: coordinator sent one `WORKFLOW_DECISION` to itself after all tasks became terminal.

The eight agents therefore produced 40 task-level message records plus one workflow decision, for **41 messages** total.

## 2. Actual dependency graph

```text
DATA_DIAGNOSTICS ───────────────┐
      │ required                │ required
      ▼                         │
BACKEND_AUDIT ◄── required ── IMPLEMENTATION_AUDIT ◄── required ── CODE_GENERATION
      │                         ▲        │
      │ required                │        ├── required ──► FRONTEND_AUDIT
      ▼                         │        │                   │ optional
FUNCTIONAL_TESTS                │        └── required ──► DEBUGGING_AUDIT
      │ required                │                              │ optional
      └──────────────► TEST_EVALUATION ◄───────────────────────┘

Optional evidence edges:
DATA_DIAGNOSTICS ── optional ──► IMPLEMENTATION_AUDIT
DEBUGGING_AUDIT ── optional ──► FUNCTIONAL_TESTS
```

More precisely, the recorded graph has 8 nodes and 11 edges:

1. codegen → implementation (required)
2. data → implementation (optional)
3. implementation → frontend (required)
4. implementation → backend (required)
5. data → backend (required)
6. implementation → debugging (required)
7. frontend → debugging (optional)
8. backend → testing (required)
9. debugging → testing (optional)
10. testing → test evaluation (required)
11. data → test evaluation (required)

The engine considers only required dependencies when deciding readiness or blocking. Optional dependencies are recorded and shown in the graph but do not delay or block a task.

## 3. Communication and execution architecture

1. `WorkflowEngine.create` inserts one workflow, eight tasks, dependency rows, and eight immutable `TASK_REQUEST` messages in SQLite.
2. `WorkflowStore` uses transactions, foreign keys, WAL journaling, a 30-second busy timeout, canonical JSON, constrained states, and duplicate-resistant primary/unique keys.
3. `_ready_tasks` changes eligible tasks to `READY` and records `TASK_HANDOFF` with dependency status and attempt metadata.
4. `_run_task` records `RUNNING` and `TASK_ACCEPTED`, then `AgentAdapter` starts the allowlisted agent script as a subprocess.
5. `AgentAdapter` records an execution in the shared progress tracker, captures stdout/stderr, enforces a 900-second timeout, validates known output paths, and finalizes PASS/FAIL evidence.
6. Successful agents produce `EVIDENCE_READY` and `TASK_COMPLETED`; failures either produce `RETRY_REQUEST` or terminal `TASK_COMPLETED` with an error.
7. Required-dependency failure causes pending descendants to become `SKIPPED` with `TASK_BLOCKED` evidence. Optional failure does not block.
8. When all tasks are terminal, the engine records PASS, FAIL, or PARTIAL and one `WORKFLOW_DECISION`.
9. A rerun of a terminal workflow returns its existing summary instead of re-executing it.
10. `recover_interrupted` converts persisted `RUNNING` tasks into `RETRY_WAIT` when attempts remain or `FAIL` when exhausted.

The Streamlit dashboard calls an allowlisted Python API rather than constructing a shell command. It refuses a new launch while a workflow is active and displays persisted workflow status, graph, handoffs, messages, task attempts, evidence, errors, and execution details.

## 4. Successful workflow evidence

### New Stage 1 execution

- Workflow ID: `stage1-audit-20261030-001`
- Type: `full_dependency_validation`
- Created: `2026-10-30T14:47:26.311+05:30`
- Completed: `2026-10-30T14:48:16.483+05:30`
- Decision: `PASS`
- Decision reason: `Task states: {'PASS': 8}`
- Tasks: 8 PASS, 0 FAIL, 0 SKIPPED
- Attempts: one per task
- Messages: 41
- Handoffs: 8 task handoff messages; dashboard graph found handoff evidence for all 11 dependency edges associated with the receiving tasks
- Evidence references: 22
- Protected artifacts: unchanged

Execution IDs:

| Agent | Execution ID |
|---|---|
| Data Diagnostics | `data-229da3ff-c1f4-41fc-94f4-b6c9a13fffe5` |
| Code Generation | `codegen-d7bfc11a-73b8-44c8-885e-0b5b186ff9fd` |
| Implementation | `implementation-2ea918b0-dd4c-460d-8ddc-837d02055fa4` |
| Frontend | `frontend-2319ba69-b6fb-415d-be93-aa4feb54cf43` |
| Backend | `backend-e2fa0fc4-24e9-4eb7-b45b-8e57397f5a9b` |
| Debugging | `debugging-d1b04ab9-a02f-4dea-abb2-ef04eef0b917` |
| Testing | `testing-8ff038ee-0d01-4241-8289-3a71945bdd43` |
| Test Evaluation | `test-ff447368-ae99-4ff5-9df5-478310b13f15` |

The dashboard query layer loaded this exact record from SQLite as 8 nodes, 11 edges, 41 messages, 8 handoffs, and 22 evidence artifacts. This verifies actual data integration; this audit did not perform a new visual browser inspection.

## 5. Failed workflow evidence

Historical workflow `workflow-3d836655-1bb0-44d8-8315-41b091153b7e` is preserved as real negative evidence:

- Type: five-agent Day 2 demonstration
- Final status: FAIL
- Data Diagnostics attempted twice and failed.
- One `RETRY_REQUEST` was recorded between attempts.
- Implementation, Backend, Testing, and Test Evaluation were marked `SKIPPED`, not falsely executed.
- Four `TASK_BLOCKED` messages preserved the failed dependency chains.
- Final state: 1 FAIL and 4 SKIPPED.

This record demonstrates bounded retry, failure propagation, and blocked-task handling in persisted production history. The unit suite separately verifies retry success, retry exhaustion, optional-dependency continuation, and interrupted-task recovery.

## 6. Test and integrity results

### Workflow-focused audit tests

Command:

```text
python3 -m unittest src.test_workflow_engine src.test_workflow_store src.test_workflow_dashboard -v
```

Result: **22 passed, 0 failed, 0 errors**.

Coverage includes dependency order, automatic handoffs, required blocking, optional dependency behavior, bounded retries, recovery, immutable messages, duplicate prevention, persistence, migration safety, dashboard queries, filtering, graph evidence, active-workflow protection, and launch allowlisting.

### Tests executed inside the new workflow

- TESTING_AGENT: 73 passed, 0 failed.
- TEST_EVALUATION_AGENT: 73 passed, 0 failed; this is an independent second execution of the same project suite, not 73 additional unique tests.
- Original GRU loaded: PASS, 105,841 parameters.
- Original GRU SHA-256: `89a29a6c58c530e8026b97f92b7119030f8ccded440c224fe1e3786a3dd854fe`.
- Scientific comparison scopes: 10/10 verified.
- SQLite integrity: `ok`.
- Before/after hashes for Original GRU, GRU-V2, GCC, SWIM, frozen Phase 2 results, and baseline integrity record: unchanged.

After this audit, persistent history contains 4 workflows, 124 workflow messages, 47 total agent executions, and no active workflow.

## 7. Autonomy assessment

| Criterion | Finding | Status |
|---|---|---|
| A. All eight agents participate | New full workflow contains and executed all eight agents. | PASS |
| B. Distinct meaningful responsibilities | Each script performs role-specific inspection, generation, testing, or scientific validation and emits evidence. | PASS |
| C. Agents receive outputs automatically | Dependency state and evidence paths are persisted and exposed through coordinator messages, but upstream artifact contents are not injected into downstream task inputs. | PARTIAL |
| D. Coordinator advances without manual commands | One trigger completed all eight tasks and the final decision. | PASS |
| E. Failures handled safely | Retries are bounded; required descendants are skipped; optional failures do not block; errors remain visible. | PASS |
| F. Reproducible complete workflow | Fixed graph, allowlisted scripts, persistent IDs/messages, protected hashes, and tests support reproduction. Agent reports are overwritten by later executions rather than versioned per workflow. | PARTIAL |
| G. Dashboard displays actual evidence | Dashboard reads the same SQLite records, and the query layer returned the new workflow correctly. No new browser rendering pass was performed in this audit. | PASS for data integration; visual state not reverified |

## 8. Remaining gaps

1. **No semantic artifact handoff.** A downstream task waits for upstream status, but its `input_configuration` remains empty and `AgentAdapter` launches the same standalone script. It does not consume the specific upstream report or structured payload to alter its work.
2. **No direct peer-to-peer communication.** All messages are routed through the coordinator. This is valid orchestration, but should not be presented as agents conversing independently.
3. **Sequential execution only.** Independent ready branches are run in a loop, not concurrently. Correctness is preserved, but the graph is not used for parallel speedup.
4. **No adaptive remediation.** Retry repeats the same deterministic command. The system does not diagnose a failure, change inputs, or apply a fix before retrying.
5. **Evidence paths are not versioned per workflow.** Agent scripts overwrite stable report filenames. SQLite preserves execution/message history, but a later run may replace the file contents referenced by an older workflow.
6. **Recovery is tested, not demonstrated in production history.** The code and unit test cover interrupted `RUNNING` tasks, but no archived real interruption/recovery record was found.
7. **Completion relies mainly on process exit and expected-path existence.** Rich validation is performed by the scripts, but the engine does not independently validate every artifact schema/content before accepting completion.
8. **Dashboard execution is synchronous.** A long workflow occupies the Streamlit request/session until completion; there is no background worker or live task streaming.
9. **Deterministic agents are not autonomous LLM agents.** Their meaningful work is fixed by code and cannot interpret novel faculty requests without implementation changes.

## 9. Recommendations for Stage 2

Stage 2 is **required only if the faculty requirement means evidence-carrying, adaptive multi-agent collaboration**, rather than deterministic dependency orchestration. The current implementation already satisfies a minimum eight-agent, single-trigger, persistent, failure-aware workflow demonstration.

Recommended priorities:

1. Version every report under `reports/workflows/<workflow_id>/<task_key>/` and store immutable artifact hashes in messages.
2. Add typed upstream artifact references to each downstream task's input configuration; validate required schemas before execution.
3. Let downstream agents explicitly read and cite predecessor outputs, then record which evidence was consumed.
4. Add a safe bounded worker queue for parallel execution of independent ready tasks and asynchronous dashboard progress.
5. Add one controlled integration test using real agents with an injected recoverable failure to create production-quality retry/recovery evidence.
6. Extend completion validation beyond exit code/path existence to artifact schema, checksum, and role-specific acceptance criteria.
7. Preserve the current deterministic description. If LLM-backed agents are later introduced, label them separately and add prompt/version/tool/audit controls rather than renaming these scripts.

## Final Stage 1 decision

**VERIFIED WITH DOCUMENTED AUTONOMY LIMITS.**

All eight deterministic task agents executed meaningful work automatically from one workflow trigger. Communication, dependency handling, retries, blocking, persistence, recovery logic, and dashboard evidence integration are implemented and tested. Stage 2 is not necessary merely to demonstrate the current deterministic eight-agent workflow, but it is necessary to claim genuine output-consuming or adaptive inter-agent collaboration.
