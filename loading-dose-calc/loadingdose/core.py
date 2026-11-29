"""Loading and maintenance dose calculations."""
from __future__ import annotations

def loading_dose(target, volume, f=1.0):
    if volume <= 0 or f <= 0: raise ValueError("volume and F must be positive")
    return target*volume/f

def maintenance_dose(target, clearance, tau, f=1.0):
    if clearance <= 0 or tau <= 0 or f <= 0: raise ValueError("inputs must be positive")
    return target*clearance*tau/f

def time_to_target(ke, fraction=0.9):
    import math
    return -math.log(1-fraction)/ke

def analyze():
    target, v, cl, tau, f = 12.0, 60.0, 9.0, 12.0, 0.8
    return {"model": "loading and maintenance", "target_mg_L": target,
            "loading_dose_mg": round(loading_dose(target, v, f), 2),
            "maintenance_dose_mg": round(maintenance_dose(target, cl, tau, f), 2),
            "tau_h": tau, "time_to_90pct_without_load_h": round(time_to_target(0.15), 2)}
