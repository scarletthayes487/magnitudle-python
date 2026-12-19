"""Fermi estimation helpers.

A Fermi estimate breaks a hard quantity into factors you can guess
one at a time, then multiplies them together. These helpers keep the
arithmetic honest: work in log space, round to the nearest order of
magnitude, and report a range instead of pretending to know more
than you do.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


def order_of_magnitude(value: float) -> int:
    """Return the power of ten nearest to ``value`` (in log space).

    >>> order_of_magnitude(3_000)
    3
    >>> order_of_magnitude(9_900)
    4
    """
    if value <= 0:
        raise ValueError("order of magnitude needs a positive value")
    return int(math.floor(math.log10(value) + 0.5))


def round_to_magnitude(value: float, digits: int = 1) -> float:
    """Round ``value`` to ``digits`` significant figures.

    >>> round_to_magnitude(48_200)
    50000.0
    >>> round_to_magnitude(48_200, digits=2)
    48000.0
    """
    if value == 0:
        return 0.0
    exponent = math.floor(math.log10(abs(value)))
    factor = 10 ** (exponent - digits + 1)
    return float(round(value / factor) * factor)


@dataclass(frozen=True)
class FermiEstimate:
    """A Fermi estimate built from named factors.

    >>> est = FermiEstimate("piano tuners", {"people": 1_000_000, "per tuner": 1 / 20_000})
    >>> est.value
    50.0
    >>> est.magnitude
    2
    """

    name: str
    factors: dict[str, float]

    @property
    def value(self) -> float:
        result = 1.0
        for factor in self.factors.values():
            if factor <= 0:
                raise ValueError("Fermi factors must be positive")
            result *= factor
        return result

    @property
    def magnitude(self) -> int:
        return order_of_magnitude(self.value)

    def band(self, spread: float = 3.0) -> tuple[float, float]:
        """Return a (low, high) range around the estimate.

        ``spread`` is the factor applied in both directions, so the
        default band covers roughly half an order of magnitude each way.
        """
        if spread < 1:
            raise ValueError("spread must be at least 1")
        return (self.value / spread, self.value * spread)

    def describe(self) -> str:
        low, high = self.band()
        parts = " x ".join(f"{k}={v:g}" for k, v in self.factors.items())
        return (
            f"{self.name}: {parts} = {self.value:g} "
            f"(about 10^{self.magnitude}, plausibly {low:g} to {high:g})"
        )


def combine_estimates(*values: float) -> float:
    """Combine independent guesses by geometric mean.

    Averaging in log space stops one wild guess from dominating.

    >>> combine_estimates(10, 1000)
    100.0
    """
    if not values:
        raise ValueError("need at least one value")
    if any(v <= 0 for v in values):
        raise ValueError("values must be positive")
    return 10 ** (sum(math.log10(v) for v in values) / len(values))
