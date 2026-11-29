import numpy as np
from ic50.core import analyze, fit, hill


def test_hill_at_ic50_is_midpoint():
    assert abs(hill(8, 0, 100, 8, 1) - 50) < 1e-9


def test_fit_recovers_ic50():
    x = np.array([0.1, 0.3, 1, 3, 10, 30, 100])
    y = hill(x, 5, 95, 8, 1.3)
    result = fit(x, y)
    assert abs(result["ic50"] - 8) < 0.5


def test_analyze_has_fit():
    assert "ic50" in analyze()["fit"]
