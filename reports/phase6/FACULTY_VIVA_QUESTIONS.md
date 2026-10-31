# Faculty Viva Questions and Concise Answers

1. **What is virtual memory?**  It is an address-translation abstraction that gives a process a large logical address space while only a subset of its pages is resident in physical RAM.
2. **Why is page replacement necessary?**  On a page fault with no free frame, the OS must remove a resident page before loading the requested page.
3. **What is a page fault?**  It is an access to a valid virtual page that is not currently resident, requiring it to be brought into memory.
4. **How do FIFO and LRU differ?**  FIFO evicts the page loaded earliest; LRU evicts the page not accessed for the longest time.
5. **What is LFU’s main limitation?**  Old accesses can dominate the frequency count, so a historically popular but currently cold page may remain resident; deterministic tie-breaking is also required.
6. **Why is OPT offline?**  Belady’s policy needs the actual next occurrence of each resident page in the future trace. A real online system cannot know that future.
7. **Why use a GRU?**  A GRU summarizes ordered access history with fewer parameters than an LSTM and can learn temporal reuse patterns beyond a fixed recency rule.
8. **What does the GRU predict?**  It estimates a resident page’s next-use distance. The policy evicts the resident with the largest predicted distance.
9. **What inputs does Original GRU use?**  Historical page identity, recency, cumulative and recent frequency, previous completed reuse interval, read/write operation, residency, and a recent sequence window.
10. **Does inference use `next_use_distance`?**  No. It is target-only during training and never supplied as an inference feature.
11. **What is feature engineering here?**  It converts the access stream into causal numerical descriptors such as recency, frequency, completed reuse history, operation, and working-set membership.
12. **Why can mean completed reuse interval help?**  It summarizes a page’s historical reuse times while using only intervals that have already completed, so it can distinguish pages with different temporal habits.
13. **Why can working-set membership be partly redundant?**  Recent-window frequency and recency already encode much of whether a page was recently active; the binary working-set feature may add limited new information by itself.
14. **What are E0, E1, E2, and E3?**  E0 is the original schema, E1 adds mean completed reuse interval, E2 adds 64-reference working-set membership, and E3 combines both.
15. **Why was E3 selected?**  It had the lowest aggregate chronological validation faults, 198,334, under the predefined selection protocol. The held-out test was not used for selection.
16. **How is validation different from testing?**  Validation selects a candidate or configuration; the frozen test partition is inspected only after selection to estimate generalization.
17. **How was the 7.16% improvement calculated?**  `(218,191 - 202,561) / 218,191 × 100`, which equals approximately 7.16%, or 15,630 fewer aggregate faults.
18. **Why is E3 not the default?**  Original GRU is the accepted frozen baseline; E3 remains experimental because it adds latency, has a measured SWIM/four-frame regression, and needs broader external validation.
19. **Why is E3 slower?**  It processes additional features and uses a slightly larger query/input representation; measured mean inference latency was approximately 14.23% higher.
20. **Did E3 win eight or nine configurations?**  The immutable held-out CSV and detailed table show nine wins and one loss. “8/10” in an earlier narrative is a documented counting error, not a changed result.
21. **Why create eight agents?**  They separate deterministic responsibilities—generation staging, integration audit, debugging, testing, frontend/backend audits, data diagnostics, and scientific evaluation—and preserve evidence for each handoff.
22. **Are the agents eight independent AI models?**  No. They are deterministic Python task agents coordinated by a dependency-aware workflow engine.
23. **How do agents communicate?**  The coordinator persists structured task requests, handoffs, evidence-ready notifications, completions, artifact hashes, and final decisions in SQLite and run-specific files.
24. **What happens when an agent fails?**  Retryable failures are retried within a limit; terminal required failures block dependent tasks; optional dependency failures do not necessarily block the branch; all states remain recorded.
25. **How does recovery work?**  On restart, interrupted running tasks are recognized from persistent workflow state and safely rescheduled under tested recovery rules.
26. **How was reproducibility verified?**  Fixed splits, recorded seeds/configuration, frozen checkpoints, artifact SHA-256 hashes, identical policy inputs, automated tests, immutable workflow evidence, and clean-package extraction tests were used.
27. **What does OPT contribute to the study?**  It provides an unattainable lower-bound oracle for page faults, helping quantify how far causal policies remain from ideal future-aware replacement.
28. **What are the main limitations?**  Only GCC and SWIM were evaluated, page size is fixed at 4 KB, CPU inference adds overhead, page IDs are hashed, and the simulator omits dirty-page, TLB, storage, and multiprocess effects.
