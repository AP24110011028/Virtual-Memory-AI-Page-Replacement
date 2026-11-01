# Lakshmi Branch Test Results

Executed on `feature/lakshmi-features` on November 1, 2026.

## Focused feature suite

The repository intentionally excludes `dataset/phase4/master_train.npz`. For verification only, the authorized original training array was temporarily linked into the ignored dataset path, all tests were run, and the link was immediately removed. The data file was not copied, staged, committed, or uploaded.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v \
  src.phase3.test_features src.phase3_5.test_phase3_5
```

Result:

```text
Ran 27 tests in 1.184s
OK
```

- Stage 3 causal feature tests: 12 passed.
- Phase 3.5A feature-selection tests: 15 passed.
- Failures: 0.
- Errors: 0.
- Skipped: 0.

## Syntax validation

`python3 -m compileall -q src/phase3_5` passed with bytecode redirected outside the repository.

## Reproduction limitation

Without the authorized training array, Stage 3's 12 causal tests remain runnable, but the Phase 3.5A test class stops at setup with a missing-file error. This is an explicit data-availability limitation, not a code failure.
