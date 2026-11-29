from loewe.core import analyze, classify, combination_index


def test_additive_case():
    assert abs(combination_index(20, 25, 40, 50) - 1) < 1e-12


def test_classification():
    assert classify(0.7) == "synergy"
    assert classify(1.5) == "antagonism"


def test_analyze():
    assert analyze()["class"] == "synergy"
