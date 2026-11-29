import numpy as np
from enzymekin.core import analyze, apparent_params, ki_from_competitive, rate


def test_rate_half_vmax_at_km():
    assert abs(float(rate(10, 100, 10)) - 50) < 1e-12


def test_recover_parameters():
    s = np.array([1, 2, 5, 10, 20, 50])
    vmax, km = apparent_params(s, rate(s, 100, 10))
    assert abs(vmax-100) < 1 and abs(km-10) < 1


def test_ki_positive():
    assert ki_from_competitive(20, 10, 10) > 0
