# Implementation Guide

`simulate(pages, frames, algorithm, next_positions=None)` validates inputs and processes each page in order. A hit increments hits and refreshes LRU ordering. A miss increments faults; if RAM is full, the selected policy chooses a victim. Rates are `hits / total` and `faults / total`. `compare()` runs all four algorithms for every requested frame count.

OPT receives precomputed future-position deques from `future_positions()`. This is isolated offline oracle logic and must never be reused by an online learned policy.

`src/pipeline.py` parses both traces, converts addresses to 4 KB pages, runs 4/8/16/32/64 frames, writes result CSVs and verifies source hashes.

