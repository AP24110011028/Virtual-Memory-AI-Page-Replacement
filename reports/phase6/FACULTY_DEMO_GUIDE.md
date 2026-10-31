# Faculty Demonstration Guide

## Before the demonstration

From the project root run:

```bash
python3 -m unittest discover -s src -p 'test*.py'
python3 -m streamlit run app/streamlit_app.py --server.port 8502
```

Confirm that the test summary is `Ran 114 tests ... OK`, then open `http://localhost:8502`. Original GRU must remain the default; Enhanced GRU E3 must remain labeled experimental.

## Demo 1 — Project overview (2 minutes)

Open **Overview**. Say: “Virtual memory divides a process address space into pages and physical memory into frames. When a referenced page is absent, a page fault occurs. If RAM is full, the replacement policy selects a resident victim.” Point out the six policies, two real traces, 4 KB page conversion, accepted Original GRU, optional E3, and offline OPT oracle.

## Demo 2 — Classical algorithms (4 minutes)

Open **Live Simulator**, expand the custom demonstration, and use `7,0,1,2,0,3,0,4` with three frames. Step through FIFO, then reset and repeat with LRU, LFU, and OPT. Explain the displayed incoming page, frames, hit/fault status, victim, and cumulative counters. Emphasize that OPT reads the remaining sequence and is therefore a theoretical offline reference, not a deployable online policy.

## Demo 3 — Original GRU (3 minutes)

Select **Original GRU**, GCC, and eight frames. Press **NEXT EVICTION**. Explain: “The model receives only historical page identity, recency, frequency, recent frequency, completed reuse history, operation, and residency. It scores every resident page and evicts the largest predicted next-use distance.” Show the prediction table and before/after RAM state. State that `next_use_distance` is a training target only.

## Demo 4 — Enhanced GRU E3 (4 minutes)

Select **Enhanced GRU (E3 — Experimental)** and press **RESET**, then **NEXT EVICTION**. Explain that E3 adds mean historical completed reuse interval and 64-reference working-set membership to the causal schema. In **Research Experiments**, show that E3 was selected using validation only. In **Performance Analytics**, show the held-out totals: Original GRU 218,191 faults, E3 202,561, reduction 15,630 (7.16%). Disclose the SWIM/four-frame regression of 123 faults, approximately 14.23% higher inference latency, and that OPT remained better everywhere. The frozen CSV shows nine E3 wins and one loss; an earlier narrative’s “8/10” is a documented counting typo.

## Demo 5 — Eight-agent automation (4 minutes)

Open **Agent Monitoring & Progress**. Select workflow `stage6-final-verification-20261030-001`. Say: “These are eight deterministic Python task agents, not eight independent LLMs.” Show the dependency graph, 41 structured messages, eight handoffs, run-specific evidence artifacts, consumption receipts, task states, and final PASS decision. Explain that SQLite persists the workflow and the dashboard reads it rather than hardcoding success.

## Demo 6 — Controlled recovery (2 minutes)

Do not damage the canonical workflow. Show the recorded unit-test evidence or run:

```bash
python3 -m unittest \
  src.test_workflow_engine.WorkflowEngineTests.test_controlled_retry_succeeds_within_limit \
  src.test_workflow_engine.WorkflowEngineTests.test_failed_required_dependency_blocks_descendants \
  src.test_workflow_engine.WorkflowEngineTests.test_recovery_of_interrupted_task \
  src.test_workflow_engine.WorkflowEngineTests.test_retry_limit_is_enforced -v
```

Explain that the fixtures use isolated temporary databases, verify retryable and terminal failure behavior, block required descendants, and recover interrupted work without touching scientific artifacts.

## Demo 7 — Final results and limitations (3 minutes)

Open **Algorithm Comparison** and **Methodology**. Explain identical chronological test partitions, frame counts 4/8/16/32/64, page faults as the primary metric, and OPT gap as a theoretical reference. Close with limitations: two workloads, fixed 4 KB pages, CPU inference overhead, hashed identities, no dirty-page writeback cost, no TLB/storage/multiprocess model, and one E3 regression. Do not claim universal AI superiority.

## Recovery plan during a live demo

- If port 8502 is occupied, use `--server.port 8503`.
- If a dashboard session becomes stale, refresh; state is session-scoped.
- If E3 cannot load, show the clear error and continue with Original GRU; never substitute LRU.
- Keep the verified ZIP available as a clean fallback.
