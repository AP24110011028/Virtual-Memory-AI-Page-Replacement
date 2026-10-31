"""Generated staging contract; it does not replace project policies."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol, Sequence

@dataclass(frozen=True)
class PolicyMetrics:
    algorithm: str
    frames: int
    total_memory_accesses: int
    page_hits: int
    page_faults: int
    hit_rate: float
    page_fault_rate: float

class ReplacementPolicy(Protocol):
    def request(self, page: int, operation: str = "R") -> dict: ...
    def metrics(self) -> dict: ...

def validate_metrics(value: PolicyMetrics) -> None:
    if value.frames <= 0: raise ValueError("frames must be positive")
    if value.page_hits + value.page_faults != value.total_memory_accesses:
        raise ValueError("hits + faults must equal total accesses")
