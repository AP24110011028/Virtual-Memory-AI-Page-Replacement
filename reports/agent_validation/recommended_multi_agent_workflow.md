# Recommended Multi-Agent Workflow

## Current finding

The safest next step is to retain the two validated custom workflows and formalize handoffs before adding more agents. The repository already has a useful separation: DATA_DIAGNOSTICS_AGENT establishes data/model evidence, and TEST_EVALUATION_AGENT establishes software/result integrity. Creating six new agents immediately would duplicate ordinary module responsibilities and weaken provenance unless each receives a narrow contract.

## Recommended workflow

### 1. Human-scoped change request

The human defines the allowed files, protected artifacts, acceptance tests, scientific constraints, and expected outputs. Every run receives an immutable task manifest containing those boundaries.

### 2. Development roles

For normal work, keep Code Generation, Implementation, Debugging, Frontend, and Backend as explicit roles within the external AI coding workflow. Require each change to record:

- files read and modified;
- protected hashes before and after;
- assumptions and unresolved risks;
- tests selected and why;
- generated output directory.

Do not call these roles independent agents until they have their own runner/configuration, bounded inputs, isolated outputs, and validation contract.

### 3. Data diagnostics gate

Run DATA_DIAGNOSTICS_AGENT before any experiment that consumes traces or a checkpoint. Failure of a source hash, page conversion, checkpoint load, or causal-feature invariant blocks the experiment.

```bash
python3 agents/coordinator.py data
```

### 4. Implementation and local tests

The external coding workflow makes changes only in an isolated branch/worktree or explicitly allowed directory. Ordinary unit tests provide fast feedback. Protected datasets, checkpoints, and frozen result files remain read-only.

### 5. Test evaluation gate

Run TEST_EVALUATION_AGENT after implementation. It must verify tests, hashes, metric arithmetic, evaluation scope, oracle constraints, and protected-artifact stability.

```bash
python3 agents/coordinator.py test
```

### 6. Combined release validation

Use the coordinator for the reproducible final gate:

```bash
python3 agents/coordinator.py both
```

Archive both output trees with a run manifest, timestamp, Python/package versions, source revision identifier, and checksums. Because this project currently lacks Git metadata, adding a version-control repository or immutable source snapshot should precede claims about future change provenance.

## Handoff contract

| Producer | Consumer | Required handoff |
|---|---|---|
| Human/research lead | Development workflow | Scope, protected paths, acceptance criteria |
| Development workflow | DATA_DIAGNOSTICS_AGENT | Candidate source plus unchanged trace/model references |
| DATA_DIAGNOSTICS_AGENT | Development workflow | Integrity status, diagnostic evidence, blocking issues |
| Development workflow | TEST_EVALUATION_AGENT | Candidate source, selected tests, expected invariants |
| TEST_EVALUATION_AGENT | Human/research lead | Test log, integrity JSON, comparison table, pass/fail conclusion |

## Future agent implementation priorities

1. **Implement a dedicated Testing Agent only if organizational requirements demand a third independent agent.** Give it software-test generation/execution responsibilities, while Agent 8 retains scientific evaluation and artifact-integrity duties.
2. **Add a provenance manifest component.** Record source snapshot hashes, environment versions, commands, timestamps, and output hashes for every agent run.
3. **Add a read-only enforcement wrapper.** Explicitly deny writes to datasets, checkpoints, baseline snapshots, and verified results during diagnostic/evaluation runs.
4. **Implement Frontend and Backend agents only when parallel development is required.** Give each a disjoint file allowlist and require the Implementation role to reconcile interfaces.
5. **Implement Code Generation and Debugging agents last.** Their scopes overlap strongly with all other engineering roles and need precise task contracts to avoid conflicting edits.

## Proposed validation sequence for future independent agents

```text
Protected-hash snapshot
        ↓
Data diagnostics gate
        ↓
One scoped development agent
        ↓
Ordinary unit/regression tests
        ↓
Test evaluation gate
        ↓
Protected-hash comparison
        ↓
Human acceptance
```

## Final counts and status

1. **Confirmed independent custom agents:** 2 — DATA_DIAGNOSTICS_AGENT and TEST_EVALUATION_AGENT.
2. **Development roles identified:** 6.
3. **External AI agents used:** 1 is directly confirmed by the current Codex development context; the exact historical number cannot be established from repository evidence.
4. **Orchestration components:** 1 — `agents/coordinator.py`.
5. **Proposed agents already existing:** Agents 7 and 8.
6. **Proposed agents requiring implementation:** Agents 1 through 6 if they must be independently invokable agents. Their responsibilities already exist as development roles and ordinary modules.
7. **Minimum two-agent requirement:** Yes for independently invokable deterministic custom workflows. Qualification: they are not persistent autonomous/LLM services.
8. **Next implementation step:** Add provenance/run manifests and write-protection enforcement first; then decide whether a distinct Testing Agent is actually required. No new agent should be implemented until its responsibilities are made non-overlapping and its validation contract is approved.

## Stop condition

This document is a design recommendation only. No additional agent, model, experiment, dashboard change, or protected-artifact modification was implemented in this phase.
