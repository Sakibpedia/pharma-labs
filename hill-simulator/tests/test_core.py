from hillsim.core import analyze, occupancy, threshold


def test_occupancy_at_ec50():
    assert abs(float(occupancy(10, 10, 2)) - 0.5) < 1e-12


def test_threshold_formula():
    assert abs(threshold(None, 10, 1, 0.5) - 10) < 1e-12


def test_analyze_bounded():
    assert all(0 <= v <= 1 for v in analyze()["occupancy"])
