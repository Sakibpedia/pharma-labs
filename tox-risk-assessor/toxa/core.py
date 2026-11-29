"""NOAEL based risk assessment helpers."""
from __future__ import annotations

def adi(noael, uncertainty_factor=100):
    if noael <= 0 or uncertainty_factor <= 0: raise ValueError("positive inputs required")
    return noael/uncertainty_factor

def margin_of_safety(noael, exposure):
    if exposure <= 0: raise ValueError("exposure must be positive")
    return noael/exposure

def hazard_quotient(exposure, adi_value):
    if adi_value <= 0: raise ValueError("ADI must be positive")
    return exposure/adi_value

def classify(hq):
    return "acceptable" if hq < 1 else "needs attention"

def analyze():
    noael, uf, exposure = 10.0, 100, 0.05
    adi_value = adi(noael, uf)
    hq = hazard_quotient(exposure, adi_value)
    return {"model": "NOAEL risk assessment", "NOAEL_mg_kg_day": noael,
            "uncertainty_factor": uf, "ADI_mg_kg_day": round(adi_value, 5),
            "exposure_mg_kg_day": exposure, "margin_of_safety": round(margin_of_safety(noael, exposure), 1),
            "hazard_quotient": round(hq, 3), "class": classify(hq)}
