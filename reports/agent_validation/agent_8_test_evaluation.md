# TEST_EVALUATION_AGENT

## Objective
Verify regression tests, frozen model identity, result arithmetic, evaluation scope, and protected-artifact integrity.

## Assigned task
Execute `agents/test_evaluation/run.py` in full validation mode.

## Execution details
- Classification: deterministic custom task agent; not an autonomous LLM agent.
- Command: `python3 agents/coordinator.py test`

## Inputs
- Existing tests, checkpoints, frozen benchmarks, manifests, and experiment results

## Outputs
- `reports/test_evaluation/tests.log`
- `reports/test_evaluation/integrity.json`
- `reports/test_evaluation/performance_comparison.csv`
- `reports/test_evaluation/summary.md`

## Validation results
- Tests run: **51**
- Test status: **PASS**
- Issues: **0**
- Protected artifacts unchanged: **True**

## Errors
- None

## Limitations
- Validates scientific evaluation artifacts; it is intentionally distinct from the functional TESTING_AGENT.

## Final status
**PASS**
