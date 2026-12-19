import pytest

from magnitudle import (
    FermiEstimate,
    combine_estimates,
    convert_length,
    convert_mass,
    convert_time,
    describe_score,
    how_many,
    human_length,
    log_error,
    order_of_magnitude,
    parse_daily,
    ratio_error,
    round_to_magnitude,
    score_guess,
)
from magnitudle.daily import FeedError


def test_order_of_magnitude():
    assert order_of_magnitude(3_000) == 3
    assert order_of_magnitude(9_900) == 4
    assert order_of_magnitude(0.04) == -1
    with pytest.raises(ValueError):
        order_of_magnitude(0)


def test_round_to_magnitude():
    assert round_to_magnitude(48_200) == 50_000.0
    assert round_to_magnitude(48_200, digits=2) == 48_000.0
    assert round_to_magnitude(0) == 0.0


def test_fermi_estimate():
    est = FermiEstimate("piano tuners", {"people": 1_000_000, "per tuner": 1 / 20_000})
    assert est.value == 50.0
    assert est.magnitude == 2
    low, high = est.band()
    assert low < est.value < high
    assert "piano tuners" in est.describe()


def test_combine_estimates():
    assert combine_estimates(10, 1000) == 100.0
    with pytest.raises(ValueError):
        combine_estimates()


def test_conversions():
    assert convert_length(1, "mi", "km") == pytest.approx(1.609344)
    assert convert_mass(1, "lb", "g") == pytest.approx(453.59237)
    assert convert_time(1, "day", "min") == 1440.0
    with pytest.raises(ValueError):
        convert_length(1, "furlong", "m")


def test_how_many_and_human_length():
    assert how_many(0.5, 2.0) == 4.0
    assert human_length(0.004) == "4 mm"
    assert human_length(0.5) == "50 cm"
    assert human_length(1_609.344) == "1.61 km"


def test_scoring():
    assert ratio_error(0.5, 1.0) == 2.0
    assert log_error(10, 1) == 1.0
    assert score_guess(1.01, 1.0).band == "spot on"
    assert score_guess(0.5, 1.0).points == 40
    assert score_guess(100, 1).band == "far off"
    assert "points" in describe_score(score_guess(0.9, 1.0))


def test_parse_daily():
    payload = {
        "gameToday": "2026-12-20",
        "sizeItUp": {
            "regular": {
                "rounds": [
                    {"target": {"name": "Lacrosse Stick Short", "realM": 1.067}},
                    {"target": {"name": "Broken"}},
                ]
            }
        },
    }
    game = parse_daily(payload)
    assert game.date == "2026-12-20"
    assert len(game.rounds) == 1
    assert game.rounds[0].size_metres == 1.067
    with pytest.raises(FeedError):
        parse_daily({})
