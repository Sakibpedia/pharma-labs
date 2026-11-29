import math
from pkone.core import analyze, auc, concentration, half_life


def test_concentration_starts_at_dose_over_volume():
    assert abs(float(concentration(0, 100, 50, 0.2)) - 2.0) < 1e-12


def test_half_life_and_auc():
    assert abs(half_life(0.1) - math.log(2) / 0.1) < 1e-12
    assert auc(100, 5) == 20


def test_analyze_shape():
    out = analyze()
    assert len(out["curve"]) == 25 and out["c0"] == 2.0
