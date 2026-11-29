"""First-order oral absorption (Bateman function)."""
from __future__ import annotations
import math
import numpy as np

def concentration(t, dose, volume, ka, ke, f=1.0):
    if abs(ka - ke) < 1e-9:
        raise ValueError("ka and ke must differ")
    t = np.asarray(t, float)
    return f*dose*ka/(volume*(ka-ke))*(np.exp(-ke*t)-np.exp(-ka*t))

def tmax(ka, ke):
    if ka <= ke:
        raise ValueError("ka must exceed ke for an interior maximum")
    return math.log(ka/ke)/(ka-ke)

def cmax(dose, volume, ka, ke, f=1.0):
    return float(concentration(tmax(ka, ke), dose, volume, ka, ke, f))

def auc(dose, cl, f=1.0):
    return f*dose/cl

def analyze():
    dose, v, ka, ke = 100.0, 50.0, 1.2, 0.15
    times = np.linspace(0, 30, 31)
    return {"model": "oral first-order absorption", "tmax_h": tmax(ka, ke),
            "cmax_mg_per_L": cmax(dose, v, ka, ke),
            "auc_mg_h_per_L": auc(dose, 0.15*v),
            "curve": [round(float(x), 4) for x in concentration(times, dose, v, ka, ke)]}
