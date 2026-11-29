import math
from pktwo.core import amounts, analyze, terminal_half_life


def test_mass_is_conserved_without_elimination():
    a = amounts([0, 1, 5], 100, 0.0, 0.3, 0.1)
    assert all(abs(row.sum() - 100) < 1e-6 for row in a)


def test_terminal_half_life_positive():
    assert terminal_half_life(0.1, 0.2, 0.1) > 0


def test_analyze_contains_phase_data():
    out = analyze()
    assert len(out["amounts_central"]) == 4
