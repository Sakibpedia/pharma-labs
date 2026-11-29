from toxa.core import adi, analyze, classify, hazard_quotient, margin_of_safety


def test_adi_formula():
    assert abs(adi(10, 100) - 0.1) < 1e-12


def test_margin_and_hq():
    assert margin_of_safety(10, 0.1) == 100
    assert hazard_quotient(0.05, 0.1) == 0.5


def test_classify():
    assert classify(0.5) == "acceptable"
    assert classify(2) == "needs attention"
