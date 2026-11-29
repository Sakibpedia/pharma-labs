"""Four-parameter logistic dose-response fitter."""
from __future__ import annotations
import numpy as np
from scipy.optimize import curve_fit

def hill(x, bottom, top, ic50, slope):
    x = np.asarray(x, float)
    return bottom + (top-bottom)/(1+(ic50/np.maximum(x, 1e-12))**slope)

def fit(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    guess = (min(y), max(y), float(np.median(x)), 1.0)
    popt, _ = curve_fit(hill, x, y, p0=guess, maxfev=20000,
                        bounds=([-1e6, -1e6, 1e-9, 0.1], [1e6, 1e6, 1e9, 10]))
    return dict(bottom=float(popt[0]), top=float(popt[1]),
                ic50=float(popt[2]), hill_slope=float(popt[3]))

def analyze():
    x = np.array([0.1, 0.3, 1, 3, 10, 30, 100])
    y = hill(x, 5, 95, 8.0, 1.3)
    return {"model": "4-parameter Hill", "fit": fit(x, y)}
