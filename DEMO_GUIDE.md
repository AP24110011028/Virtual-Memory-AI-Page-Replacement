# Simulator Demo Guide

1. Open `src/walkthrough.py` and identify `WalkthroughEvent`, `WalkthroughSimulator` and `PlaybackController`.
2. Use `[7,0,1,2,0,3,0,4]`, FIFO, three frames.
3. Step through all eight references and show one hit, seven faults, victim values and frame changes.
4. Demonstrate RESET returning to index zero with empty frames.
5. Demonstrate RUN/tick/PAUSE state transitions.
6. Run `python3 -m unittest src.test_walkthrough -v`; tests cover FIFO/LRU/LFU/OPT, Original/E3 score selection, counters, reset/playback and future-leakage boundaries.

For a full Streamlit/model demonstration, use the complete repository because this package intentionally excludes datasets and checkpoints.

