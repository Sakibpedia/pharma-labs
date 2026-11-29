from qtrisk.core import analyze, classify, safety_margin


def test_margin_formula():
    assert safety_margin(3000, 100) == 30


def test_classification():
    assert classify(5) == "high concern"
    assert classify(100) == "low concern"


def test_analyze():
    assert analyze()["margin"] == 15
