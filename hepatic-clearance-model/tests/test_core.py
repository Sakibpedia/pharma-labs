from hepaticcl.core import analyze, classify, extraction_ratio, hepatic_clearance


def test_high_extraction_approaches_flow():
    assert hepatic_clearance(90, 1, 100000) > 89


def test_low_extraction_approaches_fu_clint():
    assert abs(hepatic_clearance(1000, 0.1, 1) - 0.0999) < 0.001


def test_classify():
    assert classify(0.8) == "high extraction"
