import math
from pkoral.core import analyze, auc, cmax, concentration, tmax


def test_tmax_formula():
    assert abs(tmax(1.2, 0.15) - math.log(1.2/0.15)/(1.2-0.15)) < 1e-12


def test_cmax_matches_curve():
    assert abs(cmax(100, 50, 1.2, 0.15) - float(concentration(tmax(1.2,0.15),100,50,1.2,0.15))) < 1e-9


def test_auc_scales_with_f():
    assert abs(auc(100, 10, 0.5) - 5) < 1e-12
