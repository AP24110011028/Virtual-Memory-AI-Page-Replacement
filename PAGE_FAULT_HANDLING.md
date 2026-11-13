# Page-Fault Handling

At reset, residents and counters are empty/zero. A request is a hit when its page is in the active resident set. Otherwise faults increase by one.

If fewer than `frames` pages are resident, the page is inserted. If RAM is full, FIFO/LRU remove the oldest appropriate ordered entry, LFU minimizes frequency with last-access tie-breaking, OPT chooses farthest actual next use, and GRU policies choose maximum predicted reuse score. The returned event records the actual victim and after-state. Hits plus faults always equal processed steps.

