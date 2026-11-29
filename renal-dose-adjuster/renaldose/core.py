"""Cockcroft-Gault renal dose adjustment (educational)."""
from __future__ import annotations

def cockcroft_gault(age, weight_kg, serum_creatinine, female=False):
    if age <= 0 or weight_kg <= 0 or serum_creatinine <= 0:
        raise ValueError("inputs must be positive")
    value = (140-age)*weight_kg/(72*serum_creatinine)
    return value*0.85 if female else value

def dose_fraction(crcl, reference=90.0):
    if crcl <= 0: raise ValueError("CrCl must be positive")
    return min(1.0, max(0.1, crcl/reference))

def adjusted_dose(normal_dose, crcl):
    return normal_dose*dose_fraction(crcl)

def analyze():
    crcl = cockcroft_gault(72, 68, 1.4, female=True)
    return {"model": "Cockcroft-Gault renal adjustment", "crcl_mL_min": round(crcl, 2),
            "dose_fraction": round(dose_fraction(crcl), 3),
            "adjusted_dose_mg": round(adjusted_dose(500, crcl), 2),
            "interval_multiplier": round(1/dose_fraction(crcl), 2)}
