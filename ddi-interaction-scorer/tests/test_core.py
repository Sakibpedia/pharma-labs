from ddirisk.core import analyze, classify, ratio_score


def test_ratio_formula():
    assert ratio_score(2, 1) == 2


def test_classification():
    assert classify(0.5) == "moderate"
    assert classify(0.01, True) == "high"


def test_analyze():
    assert analyze()["CYP3A4_risk"] == "high"
