# Phase 3.5A Feature Selection — Faculty Summary

## What was done

Lakshmi’s Phase 3 causal features were examined using 20,000 GCC and 20,000 SWIM training examples. Validation and test data were not used. The work measured Pearson/Spearman association, empirical mutual information with log next-use distance, exact redundancy, computation cost, and existing validation-ablation evidence. No GRU was trained.

## Key terms

- **Feature engineering:** defining causal inputs from access history, such as mean completed reuse interval.
- **Feature selection:** deciding which existing inputs merit retention or future removal based on several kinds of evidence.
- **Feature ablation:** retraining/evaluating controlled configurations with features added or removed; Stage 4 performed E0–E3 ablation.
- **Correlation analysis:** measures linear or monotonic association between variables; it does not prove causation or predictive improvement.
- **Mutual information:** estimates general statistical dependence between one feature and the supervised target; it remains univariate and does not directly measure page faults.

## Main findings

Candidate-level historical signals were most relevant. Candidate recent-window frequency ranked first on the descriptive cross-workload MI, followed by mean historical completed reuse interval, last completed reuse, cumulative frequency, and current recency.

Mean completed reuse was especially relevant on SWIM (0.5558 nats) and remained non-equivalent to the last reuse interval. This agrees with the favorable E1/E3 validation ablation but does not prove an independent page-fault benefit.

Working-set membership was verified as exactly:

```text
1(recent_window_frequency > 0)
```

for 40,000 real training examples plus boundary tests. It adds no independent information, although explicit representation may affect optimization. `candidate_seen` was constant at one for the sampled query construction.

No ordinary feature pair crossed the predefined |Pearson| ≥ 0.85 warning threshold. Several related reuse/frequency features had strong sub-threshold associations, especially on SWIM, so future work should use controlled validation rather than automatic deletion.

## Recommendation

Keep the accepted E0–E3 schemas unchanged. For one future, separately approved experiment, consider a lean proposal that removes working-set membership and constant `candidate_seen` while preserving mean reuse and all other signals. It needs a new checkpoint and validation-only selection; it is not a proven improvement.

## Scientific caution

The mutual-information numbers are empirical 12-bin histogram estimates on uncensored training examples. Low univariate scores do not mean a feature is useless to a GRU, because sequence interactions are not captured. The held-out test remained sealed and no model was trained or promoted.
