from loadingdose.core import analyze, loading_dose, maintenance_dose


def test_loading_dose_formula():
    assert loading_dose(10, 50) == 500


def test_maintenance_accounts_for_f():
    assert maintenance_dose(10, 5, 12, 0.5) == 1200


def test_analyze_keys():
    assert "loading_dose_mg" in analyze()
