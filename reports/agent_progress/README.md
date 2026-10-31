# Agent Progress Tracking and Faculty Reports

The persistent history is stored in `reports/agent_progress/agent_progress.sqlite3`. SQLite WAL mode, full synchronization, immediate transactions, primary-key execution IDs, and a one-time historical-import marker protect the history from concurrent corruption and duplicate imports.

Every execution records a RUNNING row before the agent process starts and finalizes it as PASS, FAIL, PARTIAL, or SKIPPED. Coordinator launch errors and agent failures are retained rather than discarded.

## Run and record all agents

```bash
cd "$HOME/Desktop/Virtual Page Replacement"
python3 agents/coordinator.py all
```

Any existing coordinator command records the selected agent automatically.

## Generate a fresh faculty report

```bash
cd "$HOME/Desktop/Virtual Page Replacement"
python3 agents/progress_reports.py --root .
```

This regenerates Markdown and CSV exports from the append-preserving SQLite history. It does not alter execution records. PDF is created only when the optional ReportLab package is already available; the current verified environment reports PDF as unavailable.

## Verify the test suite

```bash
python3 -m unittest discover -s src -p 'test*.py' -v
```

## Dashboard

```bash
python3 -m streamlit run app/streamlit_app.py --server.port 8502
```

Open `http://localhost:8502`, then choose **Agent Monitoring & Progress**.

## Measurement rules

- Historical records are imported only from verifiable existing evidence and are labeled `historical-reconstructed`.
- Historical import runs once. Refreshed report files are never re-imported as new historical runs.
- Improvements and regressions compare only the same agent and `scope_key`.
- Missing values remain unavailable.
- PASS confirms the assigned task and recorded validations; it does not imply total project completion.
