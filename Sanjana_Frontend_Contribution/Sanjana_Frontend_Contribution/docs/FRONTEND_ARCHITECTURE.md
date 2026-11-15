# Frontend Architecture

```text
Sidebar selections
  -> Streamlit section renderer
  -> cached verified CSV/model loaders
  -> WalkthroughSimulator / PlaybackController
  -> cards, RAM frames, tables, Altair charts and explanations
```

The nine sections are Overview, Live Simulator, Algorithm Comparison, AI Model Lab, Research Experiments, Performance Analytics, Methodology, Agent Monitoring & Progress, and About Project. Data caches avoid repeated CSV reads; resource caches avoid repeated checkpoint loading. Session-state controller keys reset simulation only when workload, algorithm, frame count or scope changes.

Scientific decisions belong to shared backend modules. The frontend presents their returned state and must not fabricate victims or prediction scores.

