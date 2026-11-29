"""Dosing interval design from a therapeutic window."""
from __future__ import annotations
import math

def interval(cmax_target, cmin_target, ke):
    if cmax_target <= cmin_target or cmin_target <= 0 or ke <= 0:
        raise ValueError("need Cmax > Cmin > 0 and ke > 0")
    return math.log(cmax_target / cmin_target) / ke

def maintenance_dose(cmax_target, cmin_target, ke, volume, f=1.0):
    tau = interval(cmax_target, cmin_target, ke)
    return cmax_target * volume * (1 - math.exp(-ke*tau)) / f

def analyze():
    cmax, cmin, ke, v = 20.0, 5.0, 0.15, 40.0
    tau = interval(cmax, cmin, ke)
    return {"model": "therapeutic window interval", "cmax_target_mg_L": cmax,
            "cmin_target_mg_L": cmin, "ke_per_h": ke, "tau_h": round(tau, 3),
            "dose_mg": round(maintenance_dose(cmax, cmin, ke, v), 3),
            "doses_per_day": round(24/tau, 2)}
