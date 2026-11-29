from renaldose.core import adjusted_dose, analyze, cockcroft_gault, dose_fraction


def test_cockcroft_gault_female_factor():
    male = cockcroft_gault(60, 70, 1.0, False)
    female = cockcroft_gault(60, 70, 1.0, True)
    assert abs(female/male - 0.85) < 1e-12


def test_fraction_is_capped():
    assert dose_fraction(200) == 1.0


def test_adjusted_dose_positive():
    assert adjusted_dose(500, 30) > 0
