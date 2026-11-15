# Implementation Guide

1. Streamlit starts in `app/streamlit_app.py` and loads verified CSVs through schema-checking cached functions.
2. Sidebar selections choose workload, policy and frame count.
3. `get_walkthrough()` builds a `WalkthroughSimulator` and `PlaybackController` keyed by the active selections.
4. STEP processes one request; NEXT EVICTION processes real events until a victim exists; RUN advances one event per rerun; PAUSE and RESET preserve or clear state.
5. `event_panel()` renders current request, status, victim, progress, hits/faults and RAM frames.
6. For Original GRU/E3, `render_eviction_explanation()` displays actual resident scores and the selected maximum-score victim.
7. Comparison/analytics sections read frozen CSVs; they do not recompute or edit benchmark values.
8. Altair produces page-fault, hit-rate, frame-count and agent-monitoring charts.

Before evaluation, understand `render_live`, `render_comparison`, `render_analytics`, `render_agent_monitoring`, `WalkthroughSimulator.step`, and Streamlit session-state keys.

