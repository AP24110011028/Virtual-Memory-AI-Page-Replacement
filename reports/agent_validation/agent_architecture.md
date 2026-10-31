# Agent Architecture

## Current architecture

```mermaid
flowchart TD
    U[Human requirements and review] --> X[External AI coding workflow: Codex]
    X --> R1[Code generation role]
    X --> R2[Implementation role]
    X --> R3[Debugging role]
    X --> R4[Testing role]
    X --> R5[Frontend development role]
    X --> R6[Backend development role]

    R1 --> P[Project source and tests]
    R2 --> P
    R3 --> P
    R4 --> P
    R5 --> P
    R6 --> P

    C[agents/coordinator.py] --> D[DATA_DIAGNOSTICS_AGENT]
    C --> T[TEST_EVALUATION_AGENT]
    D --> DR[reports/data_diagnostics/]
    T --> TR[reports/test_evaluation/]

    A[Protected artifacts: traces, checkpoints, frozen results] --> D
    A --> T
    P --> D
    P --> T
```

The six development boxes are responsibility boundaries, not separate executables. The two custom agents are deterministic Python workflows with independent entry points. The coordinator is an ordinary sequential launcher.

## Classification map

| Component | Classification | Independently invokable | Agent-specific instructions | Isolated outputs |
|---|---|---:|---:|---:|
| Code Generation role | B/C | No | No | No |
| Implementation role | B/C | No | No | No |
| Debugging role | B/C | No | No | No |
| Testing role | C/D | Test scripts only | No | Test logs via Agent 8 |
| Frontend Development role | B/C | No | No | No |
| Backend Development role | B/C | No | No | No |
| DATA_DIAGNOSTICS_AGENT | A | Yes | Yes | Yes |
| TEST_EVALUATION_AGENT | A | Yes | Yes | Yes |
| Coordinator | D | Yes | Not agent-specific | Delegates to isolated outputs |

## Data and control boundaries

- **Protected inputs:** GCC/SWIM traces, processed datasets, `models/gru_reuse.pt`, `models/gru_reuse_v2.pt`, baseline snapshot, frozen Phase-2 results, V2 results, and hybrid results.
- **Development layer:** Ordinary source modules and the Streamlit application implement project behavior.
- **Diagnostic layer:** DATA_DIAGNOSTICS_AGENT performs read-only integrity and error/ranking analysis, then writes only its report tree.
- **Evaluation layer:** TEST_EVALUATION_AGENT runs tests and validates metrics, scope, hashes, and protected-artifact stability, then writes only its report tree.
- **Orchestration layer:** The coordinator chooses one or both workflows and propagates explicit modes. It does not merge report files or make scientific decisions.

## Provenance limitations

The project directory has no `.git` repository. Consequently, Git log, status, branches, commit messages, diffs, and authorship are unavailable. The current Codex conversation confirms one external AI coding environment, but no complete repository-local conversation archive establishes every historical agent, prompt, timestamp, or action. Source files demonstrate completed work; they do not by themselves identify who generated each line.

## Minimum two-agent assessment

The project satisfies a minimum requirement of **two independently invokable custom task workflows**: DATA_DIAGNOSTICS_AGENT and TEST_EVALUATION_AGENT. If an academic requirement defines an agent as a persistent autonomous or LLM-driven decision-maker, the current workflows would not satisfy that stricter definition. Documentation and presentations should call them deterministic custom agents/workflows and state their execution model plainly.
