# Lakshmi — Advanced Feature Selection, Redundancy Analysis and Ranking

## 1. Objective

Phase 3.5A adds a reproducible, training-only analysis of the existing causal feature schema. It measures linear/monotonic association, empirical mutual information with the established continuous next-use target, exact redundancy, cost, and prior validation ablation. It performs no model training, policy evaluation, checkpoint change, or held-out selection.

## 2. Dataset, split, and sampling

The source is the frozen `dataset/phase4/master_train.npz`, whose manifest states `test_partition_read: false`. GCC and SWIM training boundaries are source steps 1–700,000; validation is 700,001–850,000 and held-out test is 850,001–1,000,000. Validation and test arrays were not opened by the analysis package.

Only uncensored training queries were eligible because their next-use distances are exact rather than lower bounds. Uniform sampling without replacement selected 20,000 rows per workload. Seed 42 was used for GCC and the deterministic workload-offset seed 10,042 for SWIM. Selected source steps were 90–699,892 for GCC and 60–699,877 for SWIM. Available uncensored populations were 33,370 and 33,736 respectively.

The supervised label is the existing `target_log = log1p(next_use_distance)`. It is used only for offline training-split relevance estimation and never as an inference feature. Target alignment was checked against `target_bound`. Page tokens are categorical hashed embedding inputs; embedding dimensions were not misrepresented as manually engineered scalar features and page tokens were excluded from scalar correlation/MI ranking.

## 3. Actual feature inventory

The analysis treats the final event in each 16-access sequence as seven scalar event features and the scored page as nine candidate features.

Event features: recency before access, cumulative frequency, recent-window frequency, previous completed reuse distance, write flag, seen-before flag, and mean historical completed reuse interval.

Candidate features: current recency, cumulative frequency, recent-window frequency, last completed reuse distance, last-operation write flag, seen flag, residency flag, mean historical completed reuse interval, and working-set membership over 64 references.

Continuous features are clipped/log-scaled under the frozen schema. Binary values are unscaled. All features are historical/current and causally available online.

## 4. Candidate feature definitions

Mean historical completed reuse interval equals completed-gap sum divided by completed-gap count for a page. A gap enters the mean only when the repeated access occurs, so no future access is inspected. It is O(1) per update and stores two counters per observed page.

Working-set membership equals one exactly when the page’s count in the current 64-reference window is nonzero. It reuses existing window state and is O(1), but is a deterministic transformation of recent-window frequency.

## 5. Correlation methodology

Pearson correlations measure linear association. Spearman correlations are computed as Pearson over deterministic average ranks, avoiding an optional SciPy dependency while handling ties correctly. Missing/non-finite values would be median-filled after explicit replacement; none occurred. Constant features receive zero off-diagonal correlations and are flagged separately. A predeclared absolute Pearson threshold of 0.85 flags potentially redundant pairs; it does not automatically remove them.

## 6. Correlation results

No non-identical scalar pair crossed |Pearson| ≥ 0.85 in either workload. Strong but sub-threshold relationships included:

- GCC candidate cumulative frequency vs mean reuse: -0.7905.
- GCC candidate current recency vs working-set membership: -0.7876.
- GCC last completed reuse vs mean reuse: +0.7363.
- SWIM event cumulative frequency vs event mean reuse: -0.8286.
- SWIM event recent frequency vs event mean reuse: -0.8067.
- SWIM event recency vs event recent frequency: -0.8013.
- SWIM candidate last completed reuse vs candidate mean reuse: +0.7929.

These associations are expected because recency, frequency, and reuse summarize related access history. They do not prove redundancy or causation. Full Pearson and Spearman matrices and heatmaps are in `results/phase3_5/`.

## 7. Mutual information methodology

The target is continuous log next-use distance. Since scikit-learn/SciPy are not installed, the implementation uses a deterministic empirical quantile-histogram mutual-information estimator in nats. Continuous feature and target values use 12 equal-frequency rank bins; binary features remain discrete. This is an offline continuous-label dependency estimate, not classification MI, a page-fault metric, or evidence of causal improvement. Histogram estimates depend on bin choice and sample size.

## 8. Mutual information results

Top GCC features (nats):

1. candidate recent-window frequency — 0.3971;
2. candidate mean historical completed reuse — 0.3398;
3. candidate last completed reuse distance — 0.3215;
4. candidate current recency — 0.3215;
5. candidate cumulative frequency — 0.2567.

Top SWIM features:

1. candidate mean historical completed reuse — 0.5558;
2. candidate recent-window frequency — 0.5226;
3. candidate cumulative frequency — 0.4405;
4. candidate last completed reuse distance — 0.4372;
5. candidate current recency — 0.3155.

The candidate mean historical reuse interval ranks second by the descriptive mean of GCC/SWIM MI. Candidate recent-window frequency ranks first. Event-level signals are lower univariately because the recurrent model consumes a sequence and may learn interactions that a one-row univariate estimator cannot capture. Low MI is therefore not a sufficient removal criterion.

## 9. Exact redundancy analysis

For all 20,000 GCC and 20,000 SWIM samples:

```text
candidate_working_set_membership_window_64
    == 1(candidate_recent_window_frequency > 0)
```

The same equivalence passed first access, repeated access, window boundary, post-expiry, and alternating-reference fixtures. Working-set membership adds no independent information, although its explicit binary representation can still change optimization. E3 remains untouched.

`candidate_seen` was constant at one in both sampled query populations. This is a property of the current candidate builder: it scores already observed candidates after the current page is observed. It may remain a defensive schema invariant in other integrations and is not removed from frozen configurations.

## 10. Transparent feature ranking

`feature_ranking.csv` presents separate criteria rather than an unjustified aggregate score: workload-specific MI, descriptive mean MI, Pearson/Spearman target association, causality, exact redundancy, constant status, computational cost, and Stage 4 ablation context. The `descriptive_mi_rank` orders only the mean univariate MI and is explicitly not a universal usefulness score.

The leading candidate signals are recent-window frequency, mean completed reuse, last completed reuse, cumulative frequency, and current recency. Mean reuse is causal and non-equivalent, and E1/E3 validation ablation was favorable. Working-set membership is an exact redundant control; E2 was nearly neutral on aggregate validation. Binary operation/residency signals rank lower univariately but may interact with sequence state.

## 11. Computational considerations

Baseline recency/frequency/reuse lookups are O(1). Mean reuse adds two counters per observed page and one scaled scalar to event/candidate representations. Working-set membership adds no state but adds one candidate scalar. Removing two candidate scalars would only marginally reduce tensor width and feature construction; model architecture/checkpoint dimensions would become incompatible and require a separately approved future experiment.

## 12. Recommendations

- Retain candidate recent frequency, recency, cumulative frequency, last completed reuse, and mean completed reuse for future validation.
- Preserve all frozen E0–E3 definitions and checkpoints.
- Treat working-set membership as an explicit redundant control, not a new information source.
- Investigate `candidate_seen` in future schema design because it is constant in the current training query context.
- Do not remove low-univariate-MI sequence features without multivariate/validation evidence.
- Never infer page-fault improvement directly from MI or correlation.

## 13. Proposed future experiment

One proposal only, `F1_LEAN_HISTORY_PROPOSAL`, excludes exact-redundant working-set membership and constant `candidate_seen`, while retaining mean reuse and every other scalar. It is not E1 renamed, not trained, and not claimed to improve performance. It would require a new input dimension/checkpoint, training on the training split, validation-only selection, and a still-sealed held-out test.

## 14. Tests

New Phase 3.5A suite: 15 tests covering training-only access, exact target alignment, reproducible sampling, schema compatibility, Pearson/Spearman and constant handling, threshold detection, appropriate MI estimation, known dependence, exact redundancy on both workloads, boundary behavior, absence of future/oracle interfaces, deterministic ranking, byte-reproducible CSV outputs, and protected hashes.

Focused Phase 3.5A result: **15 passed, 0 failed, 0 skipped**. Full regression result: **129 passed, 0 failed, 0 skipped** in 2.302 seconds, compared with the frozen Stage 6 baseline of 114; the increase is exactly the 15 new tests.

## 15. Scientific integrity

Original GRU, E1/E2/E3, GCC/SWIM traces, Phase 2/4 frozen results, Phase 3 definitions, dashboard, orchestration, and the Stage 6 ZIP retain their previously verified hashes. No training, validation selection, held-out access, policy evaluation, or promotion occurred.

## 16. Limitations

- MI is univariate and histogram/bin dependent.
- Correlation captures linear or monotonic association, not causal contribution.
- Only uncensored sampled training queries are ranked, which changes the analyzed target distribution.
- Event analysis uses the current event row; it cannot quantify full 16-step recurrent interactions.
- Candidate sampling follows the existing shadow-LRU builder and may differ from a learned policy’s resident distribution.
- Results cover GCC/SWIM and a single established data split.
- Feature ablation evidence reflects model retraining and cannot isolate optimization variance from feature information.
