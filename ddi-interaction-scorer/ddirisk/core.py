"""CYP DDI risk triage score."""
from __future__ import annotations

def ratio_score(inhibitor_conc, ki):
    if ki <= 0 or inhibitor_conc < 0: raise ValueError("ki>0 and concentration>=0 required")
    return inhibitor_conc/ki

def classify(score, induction=False):
    if induction or score > 1: return "high"
    if score > 0.1: return "moderate"
    return "low"

def per_enzyme(concentrations, kis):
    return {enzyme: round(ratio_score(concentrations[enzyme], kis[enzyme]), 3)
            for enzyme in concentrations}

def analyze():
    values = per_enzyme({"CYP3A4": 2.0, "CYP2D6": 0.3}, {"CYP3A4": 1.0, "CYP2D6": 5.0})
    return {"model": "DDI triage", "ratios": values,
            "CYP3A4_risk": classify(values["CYP3A4"]),
            "CYP2D6_risk": classify(values["CYP2D6"])}
