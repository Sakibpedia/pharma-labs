import numpy as np
from bioequiv.core import analyze, decide, log_ratio_ci


def test_narrow_data_passes():
    logs = np.zeros(20)
    _, low, high = log_ratio_ci(logs)
    assert decide(low, high)


def test_wide_data_fails():
    assert decide(60, 140) is False


def test_analyze_bounds():
    out = analyze()
    assert out["lower_pct"] < out["upper_pct"]
