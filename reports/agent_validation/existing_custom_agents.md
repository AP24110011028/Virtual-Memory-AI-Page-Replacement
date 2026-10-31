# Existing Custom Agents

## Terminology

The repository itself calls these components “deterministic Python task agents rather than continuously running autonomous services.” That is the accurate description. Both are independently invokable, have separate instructions and runners, and write to disjoint report trees. They do not reason autonomously, edit the simulator, or run continuously.

## Agent 7 — DATA_DIAGNOSTICS_AGENT

1. **Agent name:** DATA_DIAGNOSTICS_AGENT.
2. **Responsibilities:** Verify GCC/SWIM integrity and preprocessing; verify Original GRU identity and loading; summarize prediction/ranking diagnostics; prepare understandable eviction examples; analyze V2, hybrid, and comprehensive results when explicitly selected.
3. **Relevant source files:** `agents/data_diagnostics/README.md`, `agents/data_diagnostics/instructions.md`, `agents/data_diagnostics/run.py`, and `agents/data_diagnostics/comprehensive.py`.
4. **Evidence of work:** `run.py` hashes source traces and the Original GRU, validates processed rows and address-to-page conversion, loads the checkpoint, summarizes causal diagnostic CSVs, and creates five readable eviction examples. Optional modes validate V2 or hybrid artifacts. `comprehensive.py` performs the seven-policy read-only analysis.
5. **Inputs:** `dataset/gcc.trace`, `dataset/swim.trace`, `dataset/source_files.json`, `dataset/phase2/manifest.json`, processed page CSVs, `models/gru_reuse.pt`, baseline integrity metadata, diagnostic CSVs, and optional V2/hybrid results.
6. **Outputs:** Files below `reports/data_diagnostics/`, including `integrity.json`, `diagnostic_summary.md`, `eviction_examples.md`, optional V2 reports, `hybrid_preparation/`, `hybrid_evaluation/`, and `comprehensive_analysis/`.
7. **Validation evidence:** The current full integrity report checks all 1,000,000 rows in each processed trace; reports GCC as 892,816 reads and 107,184 writes and SWIM as 932,830 reads and 67,170 writes; confirms the Original GRU loads with 105,841 parameters; and matches SHA-256 `89a29a6c58c530e8026b97f92b7119030f8ccded440c224fe1e3786a3dd854fe`. It also records a metadata warning: the Phase-2 manifest's `source_sha256` fields differ from the authoritative source-trace hashes, while the source hashes themselves verify against `dataset/source_files.json`.
8. **Current implementation status:** **A — confirmed independently implemented custom workflow.** It is independently invokable but deterministic, not a persistent autonomous service.
9. **Limitations:** It reads existing diagnostics rather than generating new model predictions in its normal mode; full validation can be I/O intensive; conclusions are limited by available artifacts; metadata warnings require human interpretation.

### Commands

```bash
python3 agents/data_diagnostics/run.py
python3 agents/data_diagnostics/run.py --smoke
python3 agents/data_diagnostics/run.py --validate-v2
python3 agents/data_diagnostics/run.py --prepare-hybrid
python3 agents/data_diagnostics/run.py --validate-hybrid
python3 agents/data_diagnostics/comprehensive.py
```

## Agent 8 — TEST_EVALUATION_AGENT

1. **Agent name:** TEST_EVALUATION_AGENT.
2. **Responsibilities:** Run regression tests; verify FIFO/LRU/LFU/OPT and Original GRU baseline integrity; validate identical evaluation scope and arithmetic; detect duplicate, missing, suspicious, or oracle-inconsistent results; evaluate optional V2/hybrid artifacts without overwriting baselines.
3. **Relevant source files:** `agents/test_evaluation/README.md`, `agents/test_evaluation/instructions.md`, `agents/test_evaluation/run.py`, and `agents/test_evaluation/comprehensive.py`.
4. **Evidence of work:** `run.py` executes the unittest suites, loads and hashes the Original GRU, checks ten configurations, verifies hits plus faults equal total accesses, validates rates, checks OPT's oracle lower-bound property, compares protected hashes before and after execution, and supports optional V2/hybrid validation. `comprehensive.py` verifies the complete seven-policy comparison.
5. **Inputs:** Test modules, baseline result CSVs, Phase-2 AI comparison files, checkpoint and integrity metadata, trace manifests, and optional V2/hybrid results.
6. **Outputs:** Files below `reports/test_evaluation/`, including `tests.log`, `integrity.json`, `performance_comparison.csv`, `summary.md`, optional V2 outputs, `hybrid_preparation/`, `hybrid_evaluation/`, and `comprehensive_analysis/`.
7. **Validation evidence:** The latest comprehensive integrity output records 40 passing tests, 70 policy/configuration rows, ten GCC/SWIM-frame configurations, identical evaluation scope, unchanged protected artifacts, and causal-source checks. An earlier root-level report records 35 passing tests before the later hybrid/comprehensive tests were added. The root report also verifies the Original GRU checksum, successful loading, 105,841 parameters, and ten verified baseline configurations.
8. **Current implementation status:** **A — confirmed independently implemented custom workflow.** It is a deterministic evaluator, not a persistent autonomous service.
9. **Limitations:** It validates existing results and code invariants but does not independently reproduce every expensive benchmark by default. Its conclusions depend on the integrity of referenced frozen artifacts and declared manifests.

### Commands

```bash
python3 agents/test_evaluation/run.py
python3 agents/test_evaluation/run.py --smoke
python3 agents/test_evaluation/run.py --validate-v2
python3 agents/test_evaluation/run.py --prepare-hybrid
python3 agents/test_evaluation/run.py --validate-hybrid
python3 agents/test_evaluation/comprehensive.py
```

## Agent coordinator

1. **Component:** `agents/coordinator.py`.
2. **Classification:** **D — ordinary orchestration script**, not an independent intelligent agent.
3. **Behavior:** Parses a workflow choice (`data`, `test`, or `both`), forwards the selected mode flags, launches each agent runner with `subprocess.run`, executes `data` before `test` for `both`, and stops on a nonzero exit code.
4. **Inputs:** Workflow selection, project root, and optional flags `--smoke`, `--validate-v2`, `--prepare-hybrid`, or `--validate-hybrid`.
5. **Outputs:** Console status plus the separate report files created by each selected workflow.
6. **Isolation:** It does not make the agents write to the same files. Data diagnostics writes below `reports/data_diagnostics/`; test evaluation writes below `reports/test_evaluation/`.

### Coordinator commands

```bash
python3 agents/coordinator.py data
python3 agents/coordinator.py test
python3 agents/coordinator.py both
python3 agents/coordinator.py both --smoke
python3 agents/coordinator.py both --validate-v2
python3 agents/coordinator.py both --prepare-hybrid
python3 agents/coordinator.py both --validate-hybrid
```

## Distinction from the proposed Testing Agent

The proposed Testing Agent is a software-development role centered on unit tests and regression behavior. TEST_EVALUATION_AGENT is already implemented and broader: it invokes tests, verifies model identity, checks evaluation partitions and metric arithmetic, audits protected artifacts, and exports comparison reports. The ordinary `test_*.py` modules are not separate agents.
