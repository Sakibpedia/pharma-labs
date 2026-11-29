"""Loewe additivity combination index."""
from __future__ import annotations

def combination_index(d1, d2, d1_alone, d2_alone):
    if min(d1_alone, d2_alone) <= 0: raise ValueError("single-agent doses must be positive")
    return d1/d1_alone + d2/d2_alone

def classify(ci, tolerance=0.1):
    if ci < 1-tolerance: return "synergy"
    if ci > 1+tolerance: return "antagonism"
    return "additive"

def analyze():
    ci = combination_index(15, 20, 40, 50)
    return {"model": "Loewe additivity", "d1": 15, "d2": 20,
            "D1_alone": 40, "D2_alone": 50, "CI": round(ci, 4), "class": classify(ci)}
