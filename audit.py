""" Inventory audit logic, kept importable so the notebook stays thin.  """


from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

DATA = Path("data")
TOLERANCE_VALUE = 50.00


@dataclass(frozen=True)
class Variance:
    sku: str
    location: str
    counted: int
    system: int

    @property
    def delta(self) -> int: 
        return self.counted - self.system

def load_counts() -> list[Variance]:
    with (DATA / "counts.csv").open(encoding="utf-8") as handle: 
        return [
            Variance(r["sku"], r["location"], int(r["counted"]), int(r["system"]))
            for r in csv.DictReader(handle)
        ]

def load_costs() -> dict[str, float]: 
    with (DATA / "valuation.csv").open(encoding="utf-8") as handle: 
        return {r["sku"]: float(r["unit_cost"]) for r in csv.DictReader(handle)}

def variances() -> list[Variance]:
    return [v for v in load_counts() if v.delta != 0]

def shrinkage_value() -> float: 
    costs = load_costs()
    return round(sum(abs(v.delta) * costs[v.sku] for v in variances()), 2)

def by_location() -> dict[str, int]:
    totals: dict[str, int] = {}
    for v in variances(): 
        totals[v.location] = totals.get(v.location, 0) + abs(v.delta)
    return dict(sorted(totals.items()))

def audit_passes() -> bool: 
    return shrinkage_value() <= TOLERANCE_VALUE