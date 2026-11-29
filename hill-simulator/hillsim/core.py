"""Hill occupancy and cooperativity simulator."""
from __future__ import annotations
import numpy as np

def occupancy(concentration, ec50, n):
    if ec50 <= 0 or n <= 0: raise ValueError("EC50 and n must be positive")
    c = np.asarray(concentration, float)
    return c**n / (ec50**n + c**n)

def threshold(concentration, ec50, n, level=0.5):
    if not 0 < level < 1: raise ValueError("level must be between 0 and 1")
    factor = level/(1-level)
    return ec50 * factor**(1/n)

def analyze():
    c = np.linspace(0, 100, 11)
    return {"model": "Hill occupancy", "ec50": 20, "n": 1.8,
            "occupancy": [round(float(v), 4) for v in occupancy(c, 20, 1.8)],
            "conc_at_90pct": round(threshold(None, 20, 1.8, 0.9), 3) if False else
            round(20*(0.9/0.1)**(1/1.8), 3)}
