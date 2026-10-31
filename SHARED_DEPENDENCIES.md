# Shared Dependencies Included for Compatibility

This shared repository retains canonical project modules because moving or duplicating them would break imports, evaluation, tests, or the existing demonstration. Inclusion in the repository or in Poojitha's dependency list is not proof of individual authorship.

| Shared dependency | Why required |
|---|---|
| `src/policies.py` | Classical comparison baseline for Original GRU/E3 evaluation and dashboard charts; OPT remains oracle-only. |
| `src/walkthrough.py` | Live simulator state, victim display, counters, and actual GRU decision visualization. |
| `src/preprocessing.py`, `src/pipeline.py` | Common trace schema and baseline integration interfaces referenced by agents and supporting tools. |
| `src/phase3/` | Lakshmi-attributed mean-reuse/working-set feature definitions consumed by E3. |
| `app/streamlit_app.py` | Shared integrated demonstration frontend. Frontend authorship is not claimed here. |
| `results/trace_statistics.csv`, Phase 2/4 tables, `results_hybrid/` | Existing dashboard loads these verified files at startup. Values were copied unchanged. |
| `diagnostics/results/diagnostic_summary.csv`, `worst_cases.csv` | Small agent diagnostic inputs; the 15.6 MB generated category table is omitted. |

The raw traces and processed page CSVs are not included because redistribution permission is undocumented and they are large. As a result, Live Simulator trace loading, preprocessing, retraining, and data-integrity agents require local restoration.
