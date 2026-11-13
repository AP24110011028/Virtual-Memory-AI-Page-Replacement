# Saumika — Virtual Memory Simulator Contribution Package

This package contains the actual stateful virtual-memory walkthrough engine and relevant tests selected for Saumika's assigned simulator responsibility. It includes shared model adapters because `src/walkthrough.py` supports both classical and GRU policies; trained checkpoints and datasets are not needed for the included toy-model tests.

Run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m unittest src.test_walkthrough -v
```

Primary file: `src/walkthrough.py`.

