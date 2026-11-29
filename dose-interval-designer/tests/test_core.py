import math
from doseinterval.core import analyze, interval, maintenance_dose


def test_interval_formula():
    assert abs(interval(20, 5, 0.15) - math.log(4)/0.15) < 1e-12


def test_invalid_window_raises():
    try: interval(5, 20, 0.1)
    except ValueError: return
    raise AssertionError("expected ValueError")


def test_dose_positive():
    assert maintenance_dose(20, 5, 0.15, 40) > 0
