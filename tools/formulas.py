"""Reported formulas. Inputs are internal scores, not displayed attributes."""
from math import sqrt, isfinite


def ball_speed(speed_score, dribbling_score, *, special=False):
    """km/h. Source RE-speed, The maths. Special mode has a smaller cut."""
    for x in (speed_score, dribbling_score):
        if not isfinite(x) or x < 0:
            raise ValueError('Expected finite, nonnegative internal scores')
    return 26.5 + 6 * sqrt(speed_score * dribbling_score) - (0.75 if special else 1.8)
