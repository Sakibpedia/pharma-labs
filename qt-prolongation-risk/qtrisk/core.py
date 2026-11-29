"""hERG margin based QT risk triage."""
from __future__ import annotations

def safety_margin(ic50, unbound_cmax):
    if ic50 <= 0 or unbound_cmax < 0: raise ValueError("invalid inputs")
    if unbound_cmax == 0: return float("inf")
    return ic50/unbound_cmax

def classify(margin):
    if margin < 10: return "high concern"
    if margin < 30: return "moderate concern"
    return "low concern"

def analyze():
    margin = safety_margin(3000, 200)
    return {"model": "hERG margin", "hERG_IC50_nM": 3000, "unbound_Cmax_nM": 200,
            "margin": round(margin, 2), "risk": classify(margin)}
