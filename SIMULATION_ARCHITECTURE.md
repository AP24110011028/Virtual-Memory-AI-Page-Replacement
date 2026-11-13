# Simulation Architecture

```text
page/operation sequence
  -> WalkthroughSimulator.step()
  -> resident lookup
  -> hit OR fault
  -> optional policy victim selection
  -> resident-frame update
  -> cumulative accounting
  -> WalkthroughEvent
  -> PlaybackController / frontend
```

Classical state uses `OrderedDict`, cumulative frequency and last-access maps. Original GRU and E3 delegate to shared policy objects that maintain their own residents/history and return actual model scores. OPT alone scans the supplied future sequence.

