"""Dissolution kinetics helpers."""
from __future__ import annotations
import math
import numpy as np

def noyes_whitney(t, cs, k, c0=0.0):
    t = np.asarray(t, float)
    return cs - (cs-c0)*np.exp(-k*t)

def higuchi(t, d, eps, a, cs):
    coefficient = d*eps*(2*a-eps*cs)
    if coefficient < 0: raise ValueError("invalid Higuchi parameters")
    return np.sqrt(coefficient*np.asarray(t, float))

def half_release_time_nw(cs, k, c0=0.0):
    return math.log(2)/k

def analyze():
    t = np.linspace(0, 24, 25)
    return {"model": "Noyes-Whitney", "Cs": 100, "k": 0.15,
            "fraction_released": [round(float(v), 2) for v in noyes_whitney(t, 100, 0.15)],
            "t50_h": round(half_release_time_nw(100, 0.15), 2)}
