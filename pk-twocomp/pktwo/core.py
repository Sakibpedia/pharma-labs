"""Two-compartment IV bolus model."""
from __future__ import annotations
import numpy as np
from scipy.linalg import expm

def amounts(t, dose, k10, k12, k21):
    matrix = np.array([[-(k12+k10), k21], [k12, -k21]], dtype=float)
    initial = np.array([dose, 0.0])
    return np.array([expm(matrix * float(time)) @ initial for time in np.asarray(t, float)])

def concentration(t, dose, volume1, k10, k12, k21):
    return amounts(t, dose, k10, k12, k21)[:, 0] / volume1

def terminal_half_life(k10, k12, k21):
    a = k10 + k12 + k21
    b = k21 * k10
    lam2 = (a + math.sqrt(max(0.0, a*a - 4*b))) / 2
    return math.log(2) / lam2 if lam2 > 0 else float("inf")

import math

def analyze():
    a = amounts([0, 1, 4, 12], 100, 0.15, 0.4, 0.2)
    return {"model": "two-compartment IV bolus", "dose_mg": 100,
            "amounts_central": [round(float(v[0]), 3) for v in a],
            "amounts_peripheral": [round(float(v[1]), 3) for v in a],
            "terminal_half_life_h": terminal_half_life(0.15, 0.4, 0.2)}
