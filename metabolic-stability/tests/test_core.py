import math
from metstab.core import analyze, half_life_from_remaining, intrinsic_clearance


def test_half_life_recovery():
    times = [0, 10, 20, 30]
    rem = [100*math.exp(-0.0693*t) for t in times]
    assert abs(half_life_from_remaining(times, rem) - 10) < 0.2


def test_clint_formula():
    assert abs(intrinsic_clearance(10, 1, 1) - 0.0693) < 1e-6


def test_analyze():
    assert "CLint_mL_per_min_per_mg" in analyze()
