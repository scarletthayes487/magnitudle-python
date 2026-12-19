# magnitudle

Estimation helpers for Python: Fermi decomposition, order-of-magnitude
rounding, scale conversions, and error-band scoring for size guesses.

If you have ever guessed the height of a doorway, the weight of a
piano, or how many piano tuners a city needs, this package gives you
the small tools that make those guesses systematic instead of lucky.
It is the companion toolkit for the daily estimation game at
[magnitudle](https://www.magnitudle.net/), and it works just as well
in a classroom, a notebook, or a quick script.

## Install

```bash
pip install magnitudle
```

## Score a size guess

Ratio-based bands treat "half the true size" and "double the true
size" as equally wrong, which is how people actually experience size
errors:

```python
from magnitudle import score_guess, describe_score

score = score_guess(guess=0.9, actual=1.067)  # metres
print(describe_score(score))
# guessed 0.9, actual 1.067: very close (under by 1.19x), 80 points
```

Bands run from "spot on" (within 5 percent) through "in the
ballpark" (within 2x) to "far off" (more than 10x out).

## Build a Fermi estimate

Break a hard quantity into factors you can guess one at a time:

```python
from magnitudle import FermiEstimate

est = FermiEstimate("piano tuners", {"people": 1_000_000, "per tuner": 1 / 20_000})
print(est.describe())
# piano tuners: people=1000000 x per tuner=5e-05 = 50 (about 10^2, plausibly 16.7 to 150)
```

`combine_estimates` merges independent guesses by geometric mean, so
one wild guess cannot dominate the result.

## Convert and compare scales

```python
from magnitudle import convert_length, human_length, how_many

convert_length(1, "mi", "km")   # 1.609344
human_length(0.004)             # '4 mm'
how_many(0.0254, 1.0)           # inches in a metre: 39.37...
```

Length, mass, and time conversions cover the units estimation work
usually needs: mm to miles, grams to tonnes, seconds to years.

## Read today's rounds

The package can read the public daily feed and hand you each round's
target and true size, ready to score against:

```python
from magnitudle import fetch_daily, score_guess

game = fetch_daily()
for round_ in game.rounds:
    print(round_.name, round_.size_metres)
```

The reader is read-only and raises a clear `FeedError` if the feed is
unreachable or its shape changes.

## Why estimation?

Estimation is a trainable skill. Fermi problems, order-of-magnitude
thinking, and honest error bands are how scientists sanity-check
results, how engineers scope projects before measuring, and how
players get better at judging the sizes of everyday objects. This
package keeps those tools small, dependency-free, and easy to read.

## License

MIT. The package has no runtime dependencies and supports Python 3.9
and later.
