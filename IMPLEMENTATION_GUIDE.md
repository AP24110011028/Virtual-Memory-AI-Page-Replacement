# Implementation Guide

`WalkthroughSimulator` validates the page/operation streams, frame count and policy, then initializes an empty ordered resident set, counters and policy history.

Each `step()`:

1. Reads exactly one page and operation.
2. Detects whether the page is resident.
3. On a hit, updates policy-specific state.
4. On a fault with free space, loads the page.
5. On a full-cache fault, obtains the policy victim, removes it and loads the new page.
6. Updates cumulative hit/fault counters and rates.
7. Returns an immutable `WalkthroughEvent` containing step, frames, status, victim and optional GRU scores.

`PlaybackController` implements STEP, RUN, PAUSE, tick and RESET while preventing more than one event per tick.

