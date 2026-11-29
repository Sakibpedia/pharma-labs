"""Bliss independence combination analysis."""
from __future__ import annotations

def expected(e1, e2):
    for value in (e1, e2):
        if not 0 <= value <= 1: raise ValueError("effects must be fractions 0..1")
    return e1 + e2 - e1*e2

def synergy_score(e1, e2, observed):
    if not 0 <= observed <= 1: raise ValueError("observed must be a fraction 0..1")
    return observed - expected(e1, e2)

def classify(score, tolerance=0.05):
    if score > tolerance: return "synergy"
    if score < -tolerance: return "antagonism"
    return "additive"

def analyze():
    e1, e2, observed = 0.4, 0.3, 0.8
    score = synergy_score(e1, e2, observed)
    return {"model": "Bliss independence", "e1": e1, "e2": e2,
            "expected": round(expected(e1, e2), 4), "observed": observed,
            "score": round(score, 4), "class": classify(score)}
