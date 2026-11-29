"""Metabolic stability and IVIVE helpers."""
from __future__ import annotations
import math
import numpy as np
from scipy.stats import linregress

def half_life_from_remaining(times, remaining):
    times = np.asarray(times, float); remaining = np.asarray(remaining, float)
    if np.any(remaining <= 0): raise ValueError("remaining must be positive")
    slope = linregress(times, np.log(remaining)).slope
    if slope >= 0: raise ValueError("non-decaying data")
    return -np.log(2)/slope

def intrinsic_clearance(t_half, volume_mL, protein_mg):
    if t_half <= 0 or protein_mg <= 0: raise ValueError("positive inputs required")
    return 0.693/t_half*volume_mL/protein_mg

def analyse_series(times, remaining, volume_mL=1.0, protein_mg=1.0):
    t = half_life_from_remaining(times, remaining)
    return {"half_life_min": t, "CLint_mL_per_min_per_mg": intrinsic_clearance(t, volume_mL, protein_mg)}

def analyze():
    times = [0, 5, 15, 30, 60]
    remaining = [100*math.exp(-0.02*t) for t in times]
    return {"model": "metabolic stability", "times_min": times,
            "remaining_pct": [round(v, 2) for v in remaining],
            **analyse_series(times, remaining)}
