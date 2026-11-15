# Sanjana — Frontend & Visualization Contribution Package

This review package contains the actual Streamlit dashboard from the Virtual Memory & AI-Based Page Replacement Simulator together with the minimum files needed to launch its main views. It is prepared for Sanjana's assigned frontend/visualization responsibility; inclusion is not proof of exclusive authorship.

## What is included

- `app/streamlit_app.py`: nine-section Streamlit dashboard, navigation, controls, cards, RAM visualization, charts and explanations.
- `src/walkthrough.py`: shared simulation backend used by the live UI.
- `src/phase2/`, `src/phase3/`, `src/phase4/`: shared causal model adapters required by dashboard imports.
- `agents/`: minimal shared modules required by the Agent Monitoring page.
- `dataset/processed/`: processed page streams required by Live Simulator; raw traces are excluded.
- `models/`: the two checkpoints actually loaded by the dashboard.
- `results/` and `results_hybrid/`: compact verified CSV inputs used by charts.
- `src/test_walkthrough.py` and `src/test_workflow_dashboard.py`: relevant tests.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m streamlit run app/streamlit_app.py --server.port 8502
```

Open `http://localhost:8502`.

The Agent Monitoring page will show an empty-history message because the mutable project SQLite database is intentionally excluded. See `CONTRIBUTION.md` and `docs/DEMO_GUIDE.md`.

