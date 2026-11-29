from proteinbind.core import analyze, apparent_vd, free_fraction


def test_free_fraction_below_one():
    assert 0 < free_fraction(0.8, 1.0) < 1


def test_vd_increases_with_fu():
    assert apparent_vd(5, 40, 0.5) < apparent_vd(5, 40, 0.8)


def test_analyze_keys():
    assert "fu" in analyze()
