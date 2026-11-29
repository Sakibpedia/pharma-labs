"""Michaelis-Menten inhibition analysis."""
from __future__ import annotations
import numpy as np
from scipy.optimize import curve_fit

def rate(s, vmax, km):
    return vmax*np.asarray(s, float)/(km+np.asarray(s, float))

def apparent_params(s, v):
    s = np.asarray(s, float); v = np.asarray(v, float)
    popt, _ = curve_fit(rate, s, v, p0=(max(v), np.median(s)), maxfev=20000)
    return float(popt[0]), float(popt[1])

def ki_from_competitive(km_app, km0, inhibitor):
    if km_app <= km0 or inhibitor <= 0: raise ValueError("unexpected parameters")
    return inhibitor/(km_app/km0 - 1)

def analyze():
    s = np.array([1, 2, 5, 10, 20, 50])
    v = rate(s, 100, 10)
    vmax, km = apparent_params(s, v)
    return {"model": "Michaelis-Menten", "Vmax": round(vmax, 2), "Km": round(km, 2),
            "example_Ki": round(ki_from_competitive(20, 10, 10), 2)}
