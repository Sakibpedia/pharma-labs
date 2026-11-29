import math
from dissolution.core import analyze, half_release_time_nw, higuchi, noyes_whitney


def test_noyes_whitney_starts_at_initial():
    assert abs(float(noyes_whitney(0, 100, 0.1)) - 0) < 1e-12


def test_higuchi_square_root():
    assert abs(higuchi([4], 1, 1, 2, 1)[0] - 12 ** 0.5) < 1e-9


def test_t50():
    assert abs(half_release_time_nw(100, 0.1) - math.log(2)/0.1) < 1e-9
