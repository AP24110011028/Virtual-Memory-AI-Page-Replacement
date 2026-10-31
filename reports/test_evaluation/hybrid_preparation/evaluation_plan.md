# Isolated future hybrid evaluation plan

## Protected development protocol

1. Implement any future hybrid in a new module and checkpoint/configuration namespace.
2. Feed it the same one-pass page and operation stream used by Original GRU.
3. Select every gate, weight, or confidence threshold on the chronological validation partition only.
4. Freeze the design and checksum before one evaluation on source steps 850001–1000000.
5. Evaluate FIFO, LRU, LFU, OPT, Original GRU, and the hybrid from cold state on identical sequences.
6. Write results to a new experiment directory; never overwrite baseline or V2 files.

## Metrics

Primary: **page faults**.

Secondary: hits, hit rate, page-fault rate, fault reduction versus Original GRU/LRU/FIFO/LFU, gap to OPT, victim agreement, and inference latency.

## Integrity rules

OPT may inspect future references only in offline evaluation. The hybrid may use current resident state, GRU scores, and historical recency/frequency features only. Original policies require no modification; the evaluator can instantiate the hybrid as an additional policy.
