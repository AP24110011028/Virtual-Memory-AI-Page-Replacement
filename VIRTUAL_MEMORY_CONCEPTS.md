# Virtual Memory Concepts

A virtual address is divided into a page number and offset. The simulator receives already converted page IDs. Physical memory is represented by a fixed number of frames.

- **Page hit:** requested page is already resident; no load is required.
- **Page fault:** requested page is absent and must be loaded.
- **Free-frame fault:** the new page is inserted without eviction.
- **Replacement fault:** all frames are occupied, so the active policy chooses a victim.

The project models reference-level hits/faults and replacement state. It does not model TLB timing, disk latency, dirty-page writeback or multiprocess scheduling.

