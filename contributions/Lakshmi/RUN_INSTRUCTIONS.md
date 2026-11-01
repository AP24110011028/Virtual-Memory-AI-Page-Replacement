# Run Instructions

## Environment

Python 3 with:

```bash
python3 -m pip install -r requirements.txt
```

Run commands from the package root.

## Standalone causal-feature tests

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v src.phase3.test_features
```

## Feature-selection tests

The complete suite requires the authorized training array at:

```text
dataset/phase4/master_train.npz
```

After restoring that file locally from the original project:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v src.phase3_5.test_phase3_5
```

## Reproduce Phase 3.5A analysis

With the same authorized array restored:

```bash
python3 -m src.phase3_5.run_analysis --root .
```

Do not use validation or held-out arrays for feature selection. Do not commit the restored dataset.
