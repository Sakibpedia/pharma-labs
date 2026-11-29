"""Plasma protein binding and distribution helpers."""
from __future__ import annotations

def free_fraction(ka, protein):
    if ka <= 0 or protein <= 0: raise ValueError("inputs must be positive")
    return 1/(1+ka*protein)

def apparent_vd(vp, vt, fu, fu_t=0.5):
    if fu_t <= 0: raise ValueError("fu_t must be positive")
    return vp + (fu/fu_t)*vt

def free_concentration(total, fu):
    return total*fu

def analyze():
    fu = free_fraction(0.8, 1.0)
    return {"model": "protein binding", "association_Ka": 0.8, "protein": 1.0,
            "fu": round(fu, 4), "apparent_Vd_L": round(apparent_vd(5, 40, fu), 2),
            "free_conc_at_total_10": round(free_concentration(10, fu), 3)}
