"""Displacement scenarios: how exposure turns into lost jobs over time."""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    name: str
    intensity: float
    horizon_years: int
    midpoint_year: float
    steepness: float

    @classmethod
    def from_assumptions(cls, name, a):
        s = a["scenarios"][name]
        return cls(name, s["intensity"], s["horizon_years"], s["midpoint_year"], s["steepness"])


def adoption(s, year):
    """Cumulative share of the scenario's final displacement reached by `year`: 0 at 0, 1 at the horizon."""
    if year <= 0:
        return 0.0
    if year >= s.horizon_years:
        return 1.0
    f = lambda t: 1.0 / (1.0 + math.exp(-s.steepness * (t - s.midpoint_year)))
    return (f(year) - f(0)) / (f(s.horizon_years) - f(0))


def displaced_by_year(s, matched):
    """New displaced workers in each year 1..horizon, summed over (occupation, exposure) pairs."""
    final = sum(o.employment * e for o, e in matched) * s.intensity
    return [final * (adoption(s, y) - adoption(s, y - 1)) for y in range(1, s.horizon_years + 1)]


def displaced_by_occupation(s, matched):
    """Total displaced by the horizon for each occupation."""
    return {o.soc: o.employment * e * s.intensity for o, e in matched}
