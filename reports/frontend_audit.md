# Streamlit Frontend Audit

## Audit scope and evidence

This audit reviewed `app/streamlit_app.py`, `src/walkthrough.py`, the verified Phase-2 result schemas, all 40 automated tests, and the live application on localhost. The dashboard source, models, datasets, algorithms, results, and experimental reports were not modified.

## 1. Current frontend architecture

The application is a single Streamlit entry point with five render functions and shared sidebar state:

1. **Overview** — selected-configuration metrics, virtual-memory flow, dataset profile, and model status.
2. **Live Memory Simulator** — trace playback, RAM frames, event metrics, and a custom classical-policy demo.
3. **Algorithm Comparison** — verified Phase-2 table, page-fault and hit-rate bars, frame-count trend lines, and GRU improvement cards.
4. **GRU-AI Intelligence Lab** — model metadata, causal feature explanations, and the latest preserved live GRU decision.
5. **Research & Results** — algorithm descriptions, workload findings, OPT gaps, V2 conclusion, and limitations.

Navigation, dataset, algorithm, and frame selections live in the persistent sidebar. Streamlit session state preserves the main and custom walkthrough controllers. CSV data uses `st.cache_data`; the Original-GRU checkpoint uses `st.cache_resource`.

The visual layer combines native Streamlit components, Altair charts, and one large inline CSS block. Backend simulation state comes from `WalkthroughSimulator` and `PlaybackController`; Original-GRU scoring comes from the frozen `GRUAI` policy.

## 2. Existing features

- GCC and SWIM selection.
- FIFO, LRU, LFU, OPT, and Original GRU (`GRU-AI`) selection.
- Frame counts 4, 8, 16, 32, and 64.
- Verified total accesses, hits, faults, hit rate, and fault rate.
- STEP, RUN, PAUSE, RESET, and adjustable playback speed.
- Per-step request, operation, result, victim, frame contents, and cumulative statistics.
- Actual GRU prediction explanation on a full-cache miss.
- Historical GRU feature table in the Intelligence Lab.
- Custom FIFO/LRU/LFU/OPT reference-string demonstration.
- Phase-2 comparisons for FIFO/LRU/LFU/OPT/Original GRU.
- Page-fault and hit-rate charts plus frame-count trends.
- Workload-specific findings and model-status explanations.
- Schema-aware CSV loading with clear missing-column errors.

## 3. Working features verified

### Algorithms and counters

FIFO, LRU, LFU, OPT, and Original GRU use the actual walkthrough backend. The 40-test suite passed, including deterministic victim selection, complete-sequence OPT behavior, cumulative hit/fault arithmetic, playback transitions, causal features, target isolation, and real GRU victim selection.

`hits + faults == processed accesses` is maintained. Rates are calculated after the current event, so the visible cumulative counters include the displayed request.

### Original GRU integration

The dashboard loads `models/gru_reuse.pt` through the verified model loader and caches it once. The live browser showed a real GRU full-cache eviction with a victim and predicted next-use score. No LRU substitution was observed. GRU progress persists when moving to the Intelligence Lab if dataset, algorithm, and frame selections still match.

### Controls and state

STEP advances one access. RUN advances through controlled reruns. PAUSE stops playback. RESET returns the simulation to empty frames and step zero. Changing dataset, algorithm, frame count, or custom-demo configuration creates a fresh controller. No duplicate-event failure appeared during live checks.

### Datasets and charts

Both GCC and SWIM loaded without exceptions. The comparison view displayed all five verified Phase-2 policies, categorical frame counts 4/8/16/32/64, and charts backed by existing CSV values. All five navigation views rendered successfully.

### Responsive behavior

At a narrow test viewport, the document and content widths matched and sampled cards had no internal horizontal overflow. CSS grid cards wrap, and metric typography uses responsive `clamp()` sizing.

## 4. Broken or incomplete features

No correctness-breaking dashboard defect was found. The following areas are incomplete or technically weak:

1. **Experimental results are stale in the UI.** V2 is mentioned only as rejected; the completed hybrid and seven-policy comprehensive analysis are absent. This is accurate for the accepted comparison but incomplete for research presentation.
2. **Only five navigation views exist.** Performance analytics, methodology, experiments, and project information are combined into broad pages rather than having dedicated information architecture.
3. **The live demo uses the first 5,000 full-trace accesses**, while charts use the final 150,000-reference test partition. The UI does not make this scope difference prominent.
4. **RUN relies on blocking `time.sleep()` followed by rerun.** It works, but long playback can feel sluggish and occupies a Streamlit execution cycle.
5. **The GRU Lab depends on a matching prior live session.** Users must discover that they need to configure GRU-AI, enter the Live Simulator, and step to a full-cache miss before the lab becomes informative.
6. **Specific configuration absence is not handled gracefully.** CSV columns are validated, but `selected_metrics(...).iloc[0]` assumes every requested row exists.
7. **Browser console warnings occur in charts.** Vega-Lite version mismatch, discrete-width fitting, and transient infinite-extent warnings were recorded. Charts remained visible, but these warnings indicate compatibility and rerender cleanup work.
8. **Custom demonstration excludes GRU-AI.** This is scientifically correct because arbitrary sequences lack the verified feature pipeline context, but the UI should explain the restriction more visibly.
9. **No dedicated accessibility audit exists.** Text accompanies hit/fault colors, which is good, but custom HTML cards provide limited semantic structure and keyboard/screen-reader behavior compared with native components.

## 5. UI/UX weaknesses

### Navigation and hierarchy

- Sidebar navigation is clear but becomes the only way to move among major views.
- Global algorithm and frame selectors remain visible on pages where they have little or no effect, which can imply that every page responds to them.
- The large hero repeats on every view and consumes valuable vertical space on laptop screens.
- Research findings, algorithm education, experiment status, and limitations compete inside one page.

### Spacing and scrolling

- A 64-frame live view creates a very long RAM grid.
- Research expanders and tables add substantial vertical scrolling.
- Two side-by-side charts are effective on desktop but dense on narrower laptop windows.
- Mobile CSS forces two columns for metrics and frames; a single-column fallback would improve very narrow screens.
- The persistent expanded sidebar reduces usable content width on smaller displays.

### Typography and clarity

- Typography and color are internally consistent, but dense explanatory text has limited line-length control outside the hero.
- Several cards use small uppercase labels, which become harder to scan at browser zoom levels above 100%.
- “Total memory accesses” in Overview refers to the 150,000-reference test partition, while “Trace accesses” refers to the one-million-reference trace. The distinction needs explicit labels.
- Improvement cards use signed percentages but do not immediately define the denominator in the card itself.

### Charts

- Charts include five verified Phase-2 policies only; V2 and hybrid research results have no separate experimental view.
- Chart colors are consistent but there is no direct data-label mode, best-policy annotation, or OPT-oracle visual separation.
- The frame-count line chart can be visually crowded with five lines and becomes harder to read on narrow screens.
- Runtime Vega-Lite warnings should be removed before presentation.

## 6. Proposed dashboard layout

### 1. Overview

Compact project summary, accepted-model status, dataset scope, key verified findings, and a small architecture flow. Reduce hero height after the landing view.

### 2. Live Simulator

Keep the current accurate playback engine. Use a two-panel desktop layout: RAM/event state on the left and controls/decision explanation on the right. Collapse 32/64-frame views into a compact scrollable or paginated frame matrix without animation in the first redesign.

### 3. Algorithm Comparison

Focus on FIFO/LRU/LFU/OPT/Original GRU verified baseline results. Clearly separate OPT with an “offline oracle” visual treatment. Add direct configuration summaries and accessible table/chart toggles.

### 4. AI Model Lab

Show Original-GRU architecture, causal features, actual resident scores, chosen victim, inference latency, and a guided link to generate a live decision. State explicitly that next-use distance is target-only.

### 5. Research Experiments

Present V2 and GRU-LRU Hybrid as rejected controlled experiments. Show acceptance criteria, wins/losses, reasons for rejection, and protected-checkpoint status. Do not mix these rows into the accepted baseline chart by default.

### 6. Performance Analytics

Provide workload/frame filters, seven-policy research tables, aggregate faults, OPT gaps, latency, and small-versus-large-frame analysis. Label every chart with dataset, frame count, partition, and measurement unit.

### 7. Methodology

Explain trace conversion, chronological 70/15/15 splitting, causal features, training target isolation, cold-start evaluation, OPT’s oracle role, and integrity checks.

### 8. About Project

Project objectives, COA relevance, technology stack, folder structure, reproducibility commands, limitations, and final conclusions.

## 7. Recommended visualizations

1. **Configuration scorecard:** faults, hit rate, and OPT gap for the active dataset/frame.
2. **Grouped page-fault bars:** accepted policies with OPT styled as a dashed or muted oracle reference.
3. **Small multiples by workload:** faults across 4/8/16/32/64 frames, avoiding seven overlapping lines.
4. **GRU decision table:** resident page, prediction, recency, frequency, and selected victim with sortable columns.
5. **Frame matrix:** compact resident cells with clear current-page, newly-loaded, hit, and victim states.
6. **Experiment outcome cards:** Original GRU versus V2 and hybrid, including acceptance-rule pass/fail.
7. **Aggregate comparison:** total faults and gap to OPT, clearly marked as cross-configuration summaries.
8. **Methodology timeline:** preprocessing → training → validation selection → frozen test evaluation.

All charts should include accessible tooltips, explicit units, textual summaries, and downloadable tables.

## 8. Implementation priorities

### Priority 1 — Information architecture and scientific scope (medium)

- Create the eight requested sections.
- Make controls contextual to the active section.
- Explicitly distinguish full trace, live-demo prefix, validation, and frozen-test scopes.
- Separate accepted baseline findings from rejected experiments.

### Priority 2 — Simulator usability (medium)

- Reduce vertical space for large frame counts.
- Add a guided empty state for GRU predictions.
- Keep controller/session behavior unchanged.
- Improve playback feedback without changing simulation timing semantics.

### Priority 3 — Analytics and charts (medium to high)

- Remove Vega-Lite warnings.
- Add responsive small multiples and accessible data labels.
- Incorporate existing comprehensive, V2, and hybrid reports in a clearly experimental section.
- Add graceful empty-row handling.

### Priority 4 — Responsive and accessibility polish (medium)

- Add single-column rules below approximately 480 px.
- Collapse or auto-hide the sidebar on narrow screens.
- Review keyboard order, focus visibility, contrast, zoom behavior, and semantic labels.
- Limit paragraph line length and reduce repeated hero height.

### Priority 5 — Maintainability (medium)

- Split theme, data access, reusable cards, charts, simulator view, and research views into small modules.
- Add frontend data-contract and render-smoke tests while preserving the 40 scientific tests.

## 9. Files that would need modification

Primary existing file:

- `app/streamlit_app.py`

Recommended new frontend-only modules:

- `app/components.py` — metric cards, event cards, frame matrix, status elements.
- `app/views.py` or `app/views/` — eight section renderers.
- `app/charts.py` — Altair specifications and responsive chart helpers.
- `app/data_access.py` — cached schema-validated result loaders.
- `app/theme.py` or `.streamlit/config.toml` — theme tokens and minimal CSS.
- `app/state.py` — session-state/controller helpers.
- `app/test_frontend.py` — schema, navigation-state, formatting, and render-smoke coverage.

Scientific backend files should not require modification. `src/walkthrough.py` should remain unchanged unless a separately reviewed playback defect is found.

## 10. Estimated implementation complexity

| Work item | Complexity | Estimate |
|---|---|---:|
| Eight-section information architecture | Medium | 1–1.5 days |
| Modular component extraction | Medium | 1–1.5 days |
| Responsive simulator/frame layout | Medium | 1 day |
| Verified and experimental analytics views | Medium–High | 1.5–2 days |
| Accessibility, warnings, and narrow-width QA | Medium | 1 day |
| Frontend regression and browser validation | Medium | 1 day |

Estimated total: **6–8 focused development days**, assuming no scientific backend changes and reuse of existing verified CSV outputs.

## Audit conclusion

The dashboard is functionally sound and scientifically connected to the correct backend. Its strongest areas are causal GRU integration, accurate walkthrough state, verified metrics, clear model status, and stable session-state navigation. The next redesign should focus on information architecture, experimental-result separation, responsive density, chart compatibility, and scientific scope labeling. No redesign should begin until the proposed structure and treatment of rejected experiments are approved.

