# Final Submission Checklist

## Scientific integrity

- [x] Original GRU SHA-256 matches `89a29a...54fe`.
- [x] E3 SHA-256 matches `f018cb...fea3`.
- [x] GCC/SWIM raw and processed traces match recorded hashes.
- [x] Frozen Phase 2 and Stage 4 result hashes match.
- [x] Stage 3 feature definitions match.
- [x] Original GRU remains default; E3 remains experimental.
- [x] Validation and held-out evidence are separated.
- [x] OPT is labeled offline/oracle.

## Functional verification

- [x] FIFO, LRU, LFU, OPT, Original GRU, and E3 initialize and execute.
- [x] Hits, faults, victims, and frame transitions are tested.
- [x] GRU inference is causal and reproducible.
- [x] Complete suite: 114 passed, 0 failed, 0 skipped.
- [x] Controlled retry, blocking, retry-limit, and recovery fixtures pass.
- [x] SQLite integrity check returns `ok`.

## Dashboard

- [x] All nine sections rendered in a real browser without uncaught exceptions.
- [x] GCC/SWIM, six algorithms, and frame selectors are present.
- [x] E3 live inference displays actual scores and victim.
- [x] Agent monitoring displays the persisted Stage 6 workflow.
- [x] Negative findings and latency tradeoff are disclosed.

## Workflow

- [x] Workflow `stage6-final-verification-20261030-001` passed.
- [x] Eight agents completed from one trigger.
- [x] 41 structured messages and eight task handoffs recorded.
- [x] Run-specific artifacts and eight consumption receipts exist.
- [x] Historical workflows were preserved.

## Faculty preparation

- [x] Demo guide prepared.
- [x] Viva question set prepared.

## Clean package

- [x] Distribution copy excludes caches, backups, and redundant project copies.
- [x] Archive integrity verified with `unzip -t`.
- [x] Exact final ZIP extracted to a separate temporary directory.
- [x] Extracted package passed 114 tests.
- [x] Extracted package loaded Original GRU and E3.
- [x] Extracted package executed all six policies.
- [x] Extracted package started Streamlit.
- [x] Extracted package completed an isolated workflow smoke test.
- [x] Contribution matrix distinguishes assignments from verified attribution.
- [ ] Team members review and sign the contribution statement if required.
- [ ] Faculty-specific cover sheet/declaration added if required by the institution.

## Package verification

- [ ] Final ZIP created and SHA-256 recorded.
- [ ] ZIP integrity verified.
- [ ] Extracted package test suite passed.
- [ ] Extracted package loads both checkpoints.
- [ ] Extracted dashboard starts.
- [ ] Extracted eight-agent workflow passes with a new package-local ID.

Unchecked institutional items do not indicate a technical failure; they require team/faculty action outside the repository.
