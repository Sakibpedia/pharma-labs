"""One-compartment IV bolus pharmacokinetics."""
from __future__ import annotations
import math
import numpy as np

def concentration(t, dose, volume, k):
    if volume <= 0 or k < 0:
        raise ValueError("volume must be positive and k non-negative")
    return dose / volume * np.exp(-k * np.asarray(t, dtype=float))

def half_life(k):
    if k <= 0: return float("inf")
    return math.log(2) / k

def clearance(k, volume):
    return k * volume

def auc(dose, cl):
    if cl <= 0: raise ValueError("clearance must be positive")
    return dose / cl

def analyze():
    dose, volume, k = 100.0, 50.0, 0.23
    times = np.linspace(0, 24, 25)
    conc = concentration(times, dose, volume, k)
    cl = clearance(k, volume)
    return {"model": "one-compartment IV bolus", "dose_mg": dose, "volume_L": volume,
            "k_per_h": k, "c0": float(conc[0]), "half_life_h": half_life(k),
            "clearance_L_per_h": cl, "auc_mg_h_per_L": auc(dose, cl),
            "curve": [round(float(v), 4) for v in conc]}
