# Stage 4 controlled feature experiment plan

Stage 3 prepares schemas only. No checkpoint is trained or evaluated here.

## Frozen experimental configurations

| ID | Event dimension | Candidate dimension | Change from E0 |
|---|---:|---:|---|
| E0 | 6 | 7 | None; accepted Original-GRU inputs. |
| E1 | 7 | 8 | Mean completed historical reuse interval. |
| E2 | 6 | 8 | Candidate working-set membership over 64 accesses. |
| E3 | 7 | 9 | Both candidates. |

All configurations retain the 16-access sequence, 8,192 embedding buckets,
100,000 prediction horizon, chronological 70/15/15 split, and cold history per
workload and partition. GCC and SWIM validation data may select the candidate;
the held-out source steps 850001–1000000 must remain sealed until selection.

## Stage 4 implementation boundary

Stage 4 must add a separate configurable dataset builder, model constructor,
trainer, and online policy. It must not alter `src/phase2/`, overwrite
`models/gru_reuse.pt`, or reuse an incompatible checkpoint dimension.

After that Stage 4 adapter exists, the intended commands are:

```text
python3 -m src.phase4.build --config E0
python3 -m src.phase4.build --config E1
python3 -m src.phase4.build --config E2
python3 -m src.phase4.build --config E3
python3 -m src.phase4.train --config E0
python3 -m src.phase4.train --config E1
python3 -m src.phase4.train --config E2
python3 -m src.phase4.train --config E3
```

These are a required Stage 4 interface specification, not commands available or
executed during Stage 3. Model selection must use validation loss and causal
validation policy results only. Evaluate the frozen test partition once after
selecting and checksumming the final configuration. Frames remain 4, 8, 16, 32,
and 64. OPT remains offline oracle-only.
