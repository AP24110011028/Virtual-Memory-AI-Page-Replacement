# Team Responsibility and Evidence Matrix

This document distinguishes **assigned responsibility** from **individually attributable implementation evidence**. The project directory is not a Git repository and contains no commit history, so it cannot scientifically prove authorship for every source line. No commits or attributions were fabricated.

| Member | Intended responsibility | Repository evidence | Verified statement | Remaining evidence needed |
|---|---|---|---|---|
| Poojitha | Overall architecture; GRU page replacement; eight-agent orchestration; integration; scientific evaluation | Stage 4 report explicitly names Poojitha’s configurable candidate architecture/training/evaluation contribution; Stage 5 integration report and orchestration artifacts exist in the canonical project | The named Stage 4 contribution and integrated project artifacts are present | Signed team confirmation or genuine source-control history for broader individual authorship |
| Lakshmi | GCC/SWIM preprocessing; feature engineering/selection; ablation support | `reports/phase3/LAKSHMI_STAGE3_FEATURE_INTEGRATION.md`; Stage 4 report explicitly identifies Lakshmi’s causal mean-reuse and working-set features | Stage 3 feature contribution is directly documented and its source files are hash-verified | Signed confirmation for preprocessing and all comparison-support work not explicitly attributed in repository records |
| Sowmika | Virtual-memory simulator; reference processing; demonstrations | Simulator modules, processed trace pipeline, walkthrough, and demo UI exist, but no repository record attributes them to Sowmika | Assigned area is documented; functionality is verified | Team statement, authored report, or genuine commit evidence before claiming individual completion |
| Sudha | FIFO, LRU, LFU, OPT; benchmark comparisons | Classical algorithms and benchmark outputs exist, but no repository record attributes them to Sudha | Assigned area is documented; algorithms and results are verified | Team statement, authored report, or genuine commit evidence before claiming individual completion |
| Sangyana | Streamlit frontend; visualization; agent-monitoring presentation | Dashboard and monitoring implementation exist, but no repository record attributes them to Sangyana | Assigned area is documented; frontend functionality is verified | Team statement, authored report, or genuine commit evidence before claiming individual completion |

## Relevant implementation evidence

- Architecture/integration: `app/streamlit_app.py`, `src/walkthrough.py`, `src/phase2/`, `src/phase4/`, `agents/`, `reports/phase5/`.
- Preprocessing/features: `src/preprocessing.py`, `src/phase2/features.py`, `src/phase3/features.py`, `dataset/processed/`, Stage 3 report.
- Simulator/demonstration: `src/policies.py`, `src/walkthrough.py`, `app/streamlit_app.py`.
- Classical algorithms: `src/algorithms/`, `src/policies.py`, `results/`.
- Frontend/monitoring: `app/streamlit_app.py`, `agents/workflow_dashboard.py`, `reports/agent_progress/`.

## Honest presentation recommendation

During evaluation, describe the table as the team’s agreed responsibility split. Claim individual completed contributions only where the report or other genuine evidence supports attribution. Obtain a signed team contribution statement before final submission if the institution requires individual marks.
