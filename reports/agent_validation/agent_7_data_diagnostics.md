# DATA_DIAGNOSTICS_AGENT

## Objective
Verify trace, preprocessing, and Original-GRU diagnostic integrity through the existing deterministic workflow.

## Assigned task
Execute `agents/data_diagnostics/run.py` in full validation mode.

## Execution details
- Classification: deterministic custom task agent; not an autonomous LLM agent.
- Command: `python3 agents/coordinator.py data`

## Inputs
- GCC/SWIM traces and processed data
- Source manifests and Original GRU checkpoint
- Archived causal diagnostics

## Outputs
- `reports/data_diagnostics/integrity.json`
- `reports/data_diagnostics/diagnostic_summary.md`
- `reports/data_diagnostics/eviction_examples.md`

## Validation results
- Trace configurations checked: **2**
- Original GRU hash match: **True**
- Original GRU loads: **True**
- Protected data/model status: **PASS**

## Errors
- None

## Limitations
- Reads existing diagnostics; OPT/future reuse remain offline explanatory evidence only.

## Final status
**PASS**
