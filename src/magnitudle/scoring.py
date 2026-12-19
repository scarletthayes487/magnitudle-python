"""Error-band scoring for size guesses.

Estimation games and classroom exercises both need a fair way to say
how close a guess was. Ratio-based bands treat "half the true size"
and "double the true size" as equally wrong, which is how people
actually experience size errors.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class GuessScore:
    guess: float
    actual: float
    ratio: float  # guess / actual
    band: str
    points: int


_BANDS = (
    (1.05, "spot on", 100),
    (1.25, "very close", 80),
    (1.5, "close", 60),
    (2.0, "in the ballpark", 40),
    (4.0, "right order of magnitude", 20),
    (10.0, "within an order of magnitude", 10),
)


def ratio_error(guess: float, actual: float) -> float:
    """Return the fold-error of a guess: 1.0 is perfect, 2.0 is off by 2x."""
    if guess <= 0 or actual <= 0:
        raise ValueError("guess and actual must be positive")
    return max(guess / actual, actual / guess)


def log_error(guess: float, actual: float) -> float:
    """Absolute log10 error. 0 is perfect; 1 means off by 10x."""
    if guess <= 0 or actual <= 0:
        raise ValueError("guess and actual must be positive")
    return abs(math.log10(guess / actual))


def score_guess(guess: float, actual: float) -> GuessScore:
    """Score a size guess against the true size.

    >>> score_guess(1.1, 1.0).band
    'very close'
    >>> score_guess(0.5, 1.0).points
    40
    """
    fold = ratio_error(guess, actual)
    for limit, label, points in _BANDS:
        if fold <= limit:
            return GuessScore(guess, actual, guess / actual, label, points)
    return GuessScore(guess, actual, guess / actual, "far off", 0)


def describe_score(score: GuessScore) -> str:
    direction = "over" if score.ratio > 1 else "under" if score.ratio < 1 else "exact"
    return (
        f"guessed {score.guess:g}, actual {score.actual:g}: "
        f"{score.band} ({direction} by {ratio_error(score.guess, score.actual):.2f}x), "
        f"{score.points} points"
    )
