"""Scale conversions and comparisons for size estimation."""

from __future__ import annotations

# Metres per unit.
_LENGTH_TO_METRES = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1_000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1_609.344,
}

# Kilograms per unit.
_MASS_TO_KG = {
    "g": 0.001,
    "kg": 1.0,
    "t": 1_000.0,
    "oz": 0.028349523125,
    "lb": 0.45359237,
}

# Seconds per unit.
_TIME_TO_SECONDS = {
    "s": 1.0,
    "min": 60.0,
    "h": 3_600.0,
    "day": 86_400.0,
    "week": 604_800.0,
    "year": 31_557_600.0,
}


def _convert(value: float, source: str, target: str, table: dict[str, float]) -> float:
    try:
        return value * table[source] / table[target]
    except KeyError as exc:
        raise ValueError(f"unknown unit: {exc.args[0]!r}") from None


def convert_length(value: float, source: str, target: str) -> float:
    """Convert between length units (mm, cm, m, km, in, ft, yd, mi).

    >>> round(convert_length(1, "mi", "km"), 3)
    1.609
    """
    return _convert(value, source, target, _LENGTH_TO_METRES)


def convert_mass(value: float, source: str, target: str) -> float:
    """Convert between mass units (g, kg, t, oz, lb)."""
    return _convert(value, source, target, _MASS_TO_KG)


def convert_time(value: float, source: str, target: str) -> float:
    """Convert between time units (s, min, h, day, week, year)."""
    return _convert(value, source, target, _TIME_TO_SECONDS)


def how_many(part: float, whole: float) -> float:
    """How many ``part``-sized things fit in ``whole`` (same units).

    >>> how_many(0.0254, 1.0)  # inches in a metre, roughly
    39.37007874015748
    """
    if part <= 0:
        raise ValueError("part must be positive")
    return whole / part


def human_length(metres: float) -> str:
    """Format a length in metres the way a person would say it.

    >>> human_length(0.004)
    '4 mm'
    >>> human_length(1_609.344)
    '1.61 km'
    """
    if metres < 0:
        raise ValueError("length must not be negative")
    if metres < 0.01:
        return f"{metres * 1000:g} mm"
    if metres < 1:
        return f"{metres * 100:g} cm"
    if metres < 1000:
        return f"{metres:g} m"
    return f"{metres / 1000:.3g} km"
