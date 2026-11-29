from bliss.core import analyze, classify, expected, synergy_score


def test_expected_formula():
    assert abs(expected(0.5, 0.5) - 0.75) < 1e-12


def test_synergy_and_antagonism():
    assert classify(0.2) == "synergy"
    assert classify(-0.2) == "antagonism"


def test_analyze():
    assert analyze()["class"] == "synergy"
