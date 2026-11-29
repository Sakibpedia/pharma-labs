"""Bioequivalence CI using the log-ratio approach."""
from __future__ import annotations
import numpy as np
from scipy.stats import t

LOWER, UPPER = 80.0, 125.0

def log_ratio_ci(log_ratios, confidence=0.90):
    x = np.asarray(log_ratios, float)
    if x.size < 2: raise ValueError("need at least two observations")
    n = x.size
    mean = float(x.mean()); sd = float(x.std(ddof=1)); se = sd/np.sqrt(n)
    critical = t.ppf((1+confidence)/2, n-1)
    return mean, np.exp(mean-critical*se)*100, np.exp(mean+critical*se)*100

def decide(lower, upper):
    return lower >= LOWER and upper <= UPPER

def analyze():
    rng = np.random.default_rng(2)
    logs = rng.normal(0, 0.08, 24)
    mean, low, high = log_ratio_ci(logs)
    return {"model": "bioequivalence 90% CI", "n": 24,
            "geometric_mean_ratio_pct": round(float(np.exp(mean))*100, 2),
            "lower_pct": round(float(low), 2), "upper_pct": round(float(high), 2),
            "passes_80_125": decide(low, high)}
