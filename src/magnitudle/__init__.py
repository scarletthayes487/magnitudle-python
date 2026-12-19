"""Estimation helpers: Fermi decomposition, scales, and guess scoring.

Quick start:

    >>> from magnitudle import score_guess, convert_length
    >>> score_guess(0.9, 1.067).band
    'very close'
    >>> round(convert_length(1, "ft", "cm"), 2)
    30.48
"""

from .daily import DailyGame, DailyRound, FeedError, fetch_daily, parse_daily
from .fermi import FermiEstimate, combine_estimates, order_of_magnitude, round_to_magnitude
from .scales import convert_length, convert_mass, convert_time, how_many, human_length
from .scoring import GuessScore, describe_score, log_error, ratio_error, score_guess

__version__ = "1.0.0"

__all__ = [
    "DailyGame",
    "DailyRound",
    "FeedError",
    "FermiEstimate",
    "GuessScore",
    "combine_estimates",
    "convert_length",
    "convert_mass",
    "convert_time",
    "describe_score",
    "fetch_daily",
    "how_many",
    "human_length",
    "log_error",
    "order_of_magnitude",
    "parse_daily",
    "ratio_error",
    "round_to_magnitude",
    "score_guess",
]
