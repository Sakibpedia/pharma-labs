"""Specifications for tools 11-20."""
import math
import numpy as np

NUMPY = "'numpy'"
NUMPY_SCIPY = "'numpy', 'scipy'"

SPECS = []

# 11 -----------------------------------------------------------------------
SPECS.append(dict(
    name="loewe-synergy", package="loewe",
    title="Loewe Additivity Combination Index",
    description="Compute a combination index using the Loewe additivity reference model.",
    why="Loewe additivity assumes a drug does not interact with itself. A combination index below one indicates synergy under this reference, independently of Bliss independence.",
    formula="CI = d1/D1 + d2/D2 (at a fixed effect level)",
    steps=["Enter single-agent doses at the target effect", "Enter doses used in combination", "Compute the combination index", "Classify the interaction"],
    preview=[1/(1+i*0.15) for i in range(25)],
    deps=NUMPY,
    usecases=[
        ("Fixed-effect comparison", "Both drugs reach 50% effect alone at known doses.", "The CI says whether the combination needs less total drug."),
        ("Dose-sparing claim", "A pair allows lower doses of each agent.", "CI below one supports a dose-sparing interpretation."),
        ("Mechanism contrast", "Two pairs have the same Bliss score.", "Loewe can classify them differently, which is scientifically informative."),
        ("Follow-up design", "A screen finds a strong pair.", "CI guides which dose ratio to test in confirmatory experiments."),
    ],
    core='''"""Loewe additivity combination index."""
from __future__ import annotations

def combination_index(d1, d2, d1_alone, d2_alone):
    if min(d1_alone, d2_alone) <= 0: raise ValueError("single-agent doses must be positive")
    return d1/d1_alone + d2/d2_alone

def classify(ci, tolerance=0.1):
    if ci < 1-tolerance: return "synergy"
    if ci > 1+tolerance: return "antagonism"
    return "additive"

def analyze():
    ci = combination_index(15, 20, 40, 50)
    return {"model": "Loewe additivity", "d1": 15, "d2": 20,
            "D1_alone": 40, "D2_alone": 50, "CI": round(ci, 4), "class": classify(ci)}
''',
    tests='''from loewe.core import analyze, classify, combination_index


def test_additive_case():
    assert abs(combination_index(20, 25, 40, 50) - 1) < 1e-12


def test_classification():
    assert classify(0.7) == "synergy"
    assert classify(1.5) == "antagonism"


def test_analyze():
    assert analyze()["class"] == "synergy"
''',
))

# 12 -----------------------------------------------------------------------
SPECS.append(dict(
    name="hill-simulator", package="hillsim",
    title="Hill Coefficient and Threshold Simulator",
    description="Explore cooperativity, threshold behaviour and receptor occupancy with Hill curves.",
    why="The Hill coefficient controls how steep a response is. Simulating several slopes makes threshold effects and switch-like behaviour intuitive.",
    formula="theta = C^n / (EC50^n + C^n)",
    steps=["Set EC50 and a list of Hill coefficients", "Simulate occupancy over concentration", "Compare steepness and thresholds", "Export curves"],
    preview=[1/(1+(10**((12-i)/6))**1.5) for i in range(25)],
    deps=NUMPY,
    usecases=[
        ("Cooperativity teaching", "A receptor binds oxygen cooperatively.", "n>1 gives a sigmoidal, switch-like curve."),
        ("Threshold detection", "A cellular response only appears above a concentration.", "A high Hill slope models a sharp threshold."),
        ("Partial occupancy", "A ligand occupies only a fraction of receptors.", "The curve quantifies occupancy at each concentration."),
        ("Sensitivity analysis", "Small measurement errors near EC50 matter most.", "The steepest part of the curve identifies that region."),
    ],
    core='''"""Hill occupancy and cooperativity simulator."""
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
''',
    tests='''from hillsim.core import analyze, occupancy, threshold


def test_occupancy_at_ec50():
    assert abs(float(occupancy(10, 10, 2)) - 0.5) < 1e-12


def test_threshold_formula():
    assert abs(threshold(None, 10, 1, 0.5) - 10) < 1e-12


def test_analyze_bounded():
    assert all(0 <= v <= 1 for v in analyze()["occupancy"])
''',
))

# 13 -----------------------------------------------------------------------
SPECS.append(dict(
    name="enzyme-inhibition", package="enzymekin",
    title="Enzyme Inhibition Mechanism Fitter",
    description="Distinguish competitive, non-competitive and uncompetitive inhibition from rate data.",
    why="Mechanism matters for drug design. The pattern of changes in apparent Km and Vmax identifies the inhibition type.",
    formula="v = Vmax*[S]/(Km(1+[I]/Ki)+[S]) for competitive inhibition",
    steps=["Supply rates across substrate and inhibitor levels", "Fit apparent Km and Vmax", "Compare patterns", "Estimate Ki"],
    preview=[100*i/(10+i) for i in range(1, 26)],
    deps=NUMPY_SCIPY,
    usecases=[
        ("Hit characterisation", "A screening hit reduces activity.", "A competitive pattern suggests active-site binding."),
        ("Ki estimation", "A team needs a reversible inhibition constant.", "Fitting across inhibitor concentrations yields Ki."),
        ("Mechanism discrimination", "Two compounds have the same IC50.", "Different Km/Vmax patterns reveal different mechanisms."),
        ("Assay design", "Substrate concentration affects apparent IC50.", "The model shows why IC50 depends on [S] for competitive inhibitors."),
    ],
    core='''"""Michaelis-Menten inhibition analysis."""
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
''',
    tests='''import numpy as np
from enzymekin.core import analyze, apparent_params, ki_from_competitive, rate


def test_rate_half_vmax_at_km():
    assert abs(float(rate(10, 100, 10)) - 50) < 1e-12


def test_recover_parameters():
    s = np.array([1, 2, 5, 10, 20, 50])
    vmax, km = apparent_params(s, rate(s, 100, 10))
    assert abs(vmax-100) < 1 and abs(km-10) < 1


def test_ki_positive():
    assert ki_from_competitive(20, 10, 10) > 0
''',
))

# 14 -----------------------------------------------------------------------
SPECS.append(dict(
    name="metabolic-stability", package="metstab",
    title="In Vitro Metabolic Stability Scaler",
    description="Estimate in vitro half-life, intrinsic clearance and hepatic scaling.",
    why="Metabolic stability screens are usually run in microsomes or hepatocytes. Scaling them to whole-liver clearance helps rank compounds before animal studies.",
    formula="CLint = 0.693 / t1/2 * (incubation volume / protein amount)",
    steps=["Enter time points and percent remaining", "Fit the log-linear slope", "Compute half-life and CLint", "Scale with a liver factor"],
    preview=[100*math.exp(-0.12*t) for t in range(25)],
    deps=NUMPY_SCIPY,
    usecases=[
        ("Compound ranking", "Several analogues are screened.", "A longer in vitro half-life suggests lower intrinsic clearance."),
        ("Species comparison", "Mouse and human microsomes give different slopes.", "Scaled CLint highlights species differences."),
        ("IVIVE planning", "A team needs a starting clearance for a model.", "The scaled value feeds a well-stirred hepatic model."),
        ("Assay QC", "Percent remaining does not decline monotonically.", "The fit warns that the assay may be unreliable."),
    ],
    core='''"""Metabolic stability and IVIVE helpers."""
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
''',
    tests='''import math
from metstab.core import analyze, half_life_from_remaining, intrinsic_clearance


def test_half_life_recovery():
    times = [0, 10, 20, 30]
    rem = [100*math.exp(-0.0693*t) for t in times]
    assert abs(half_life_from_remaining(times, rem) - 10) < 0.2


def test_clint_formula():
    assert abs(intrinsic_clearance(10, 1, 1) - 0.0693) < 1e-6


def test_analyze():
    assert "CLint_mL_per_min_per_mg" in analyze()
''',
))

# 15 -----------------------------------------------------------------------
SPECS.append(dict(
    name="ddi-interaction-scorer", package="ddirisk",
    title="CYP DDI Risk Scorer",
    description="Score drug-drug interaction risk from inhibitor potency, exposure and induction signals.",
    why="A simple [I]/Ki style score is often used to triage whether a compound needs a clinical DDI study.",
    formula="R = [I]/Ki ; R > 0.1 suggests further investigation",
    steps=["Enter inhibitor concentration and Ki", "Add induction evidence", "Compute a categorical risk", "Document assumptions"],
    preview=[0.02+0.15*i/24 for i in range(25)],
    deps=NUMPY,
    usecases=[
        ("Early triage", "A hit inhibits CYP3A4 in vitro.", "The ratio indicates whether a follow-up assay is needed."),
        ("Multiple enzymes", "Several CYPs are inhibited.", "Scores are computed per enzyme and ranked."),
        ("Induction signals", "A compound increases enzyme expression.", "An induction flag raises the risk category."),
        ("Study design", "A clinical DDI study is being planned.", "The score supports choosing which probe substrate to test."),
    ],
    core='''"""CYP DDI risk triage score."""
from __future__ import annotations

def ratio_score(inhibitor_conc, ki):
    if ki <= 0 or inhibitor_conc < 0: raise ValueError("ki>0 and concentration>=0 required")
    return inhibitor_conc/ki

def classify(score, induction=False):
    if induction or score > 1: return "high"
    if score > 0.1: return "moderate"
    return "low"

def per_enzyme(concentrations, kis):
    return {enzyme: round(ratio_score(concentrations[enzyme], kis[enzyme]), 3)
            for enzyme in concentrations}

def analyze():
    values = per_enzyme({"CYP3A4": 2.0, "CYP2D6": 0.3}, {"CYP3A4": 1.0, "CYP2D6": 5.0})
    return {"model": "DDI triage", "ratios": values,
            "CYP3A4_risk": classify(values["CYP3A4"]),
            "CYP2D6_risk": classify(values["CYP2D6"])}
''',
    tests='''from ddirisk.core import analyze, classify, ratio_score


def test_ratio_formula():
    assert ratio_score(2, 1) == 2


def test_classification():
    assert classify(0.5) == "moderate"
    assert classify(0.01, True) == "high"


def test_analyze():
    assert analyze()["CYP3A4_risk"] == "high"
''',
))

# 16 -----------------------------------------------------------------------
SPECS.append(dict(
    name="qt-prolongation-risk", package="qtrisk",
    title="hERG / QT Prolongation Risk Estimator",
    description="Estimate a safety margin from hERG potency and unbound plasma concentration.",
    why="Blockade of the hERG channel is associated with QT prolongation. A concentration-to-IC50 margin is a common early safety triage metric.",
    formula="margin = hERG IC50 / unbound Cmax ; margin < 30 is a flag",
    steps=["Enter hERG IC50 and unbound Cmax", "Compute the safety margin", "Classify the risk", "List follow-up actions"],
    preview=[30/(1+i*0.2) for i in range(25)],
    deps=NUMPY,
    usecases=[
        ("Lead optimisation", "A potent compound has weak hERG activity.", "A large margin supports progression."),
        ("Safety flag", "hERG potency is close to plasma levels.", "A small margin triggers a follow-up patch clamp study."),
        ("Free vs total", "Only total concentration was measured.", "Using free concentration gives a more meaningful margin."),
        ("Portfolio review", "Many compounds are ranked.", "Margins allow a consistent comparison across series."),
    ],
    core='''"""hERG margin based QT risk triage."""
from __future__ import annotations

def safety_margin(ic50, unbound_cmax):
    if ic50 <= 0 or unbound_cmax < 0: raise ValueError("invalid inputs")
    if unbound_cmax == 0: return float("inf")
    return ic50/unbound_cmax

def classify(margin):
    if margin < 10: return "high concern"
    if margin < 30: return "moderate concern"
    return "low concern"

def analyze():
    margin = safety_margin(3000, 200)
    return {"model": "hERG margin", "hERG_IC50_nM": 3000, "unbound_Cmax_nM": 200,
            "margin": round(margin, 2), "risk": classify(margin)}
''',
    tests='''from qtrisk.core import analyze, classify, safety_margin


def test_margin_formula():
    assert safety_margin(3000, 100) == 30


def test_classification():
    assert classify(5) == "high concern"
    assert classify(100) == "low concern"


def test_analyze():
    assert analyze()["margin"] == 15
''',
))

# 17 -----------------------------------------------------------------------
SPECS.append(dict(
    name="formulation-dissolution", package="dissolution",
    title="Dissolution and Release Kinetics Modeler",
    description="Model drug release with Noyes-Whitney and Higuchi approximations.",
    why="Dissolution rate can control absorption for poorly soluble drugs. Two simple models cover sink conditions and matrix diffusion.",
    formula="Noyes-Whitney: dC/dt = k*(Cs-C); Higuchi: Q = sqrt(D*eps*(2A-eps*Cs)*t)",
    steps=["Choose the release model", "Enter solubility and diffusion inputs", "Generate a release profile", "Compare half-release times"],
    preview=[100*(1-math.exp(-0.15*t)) for t in range(25)],
    deps=NUMPY,
    usecases=[
        ("Immediate release", "A tablet dissolves rapidly.", "The Noyes-Whitney curve approaches the saturation limit."),
        ("Matrix tablet", "A polymer matrix controls release.", "Higuchi gives the square-root-of-time profile."),
        ("Formulation screening", "Two excipients change the release rate.", "Compare the fitted rate constants."),
        ("IVIVC exploration", "Dissolution and plasma data are both available.", "A release profile can be aligned with absorption."),
    ],
    core='''"""Dissolution kinetics helpers."""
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
''',
    tests='''import math
from dissolution.core import analyze, half_release_time_nw, higuchi, noyes_whitney


def test_noyes_whitney_starts_at_initial():
    assert abs(float(noyes_whitney(0, 100, 0.1)) - 0) < 1e-12


def test_higuchi_square_root():
    assert abs(higuchi([4], 1, 1, 2, 1)[0] - 12 ** 0.5) < 1e-9


def test_t50():
    assert abs(half_release_time_nw(100, 0.1) - math.log(2)/0.1) < 1e-9
''',
))

# 18 -----------------------------------------------------------------------
SPECS.append(dict(
    name="solubility-ph-predictor", package="solubilityph",
    title="pH-Solubility Predictor for Ionisable Drugs",
    description="Predict how pH changes the solubility of weak acids and weak bases.",
    why="A weakly basic drug can be far more soluble in the stomach than in the intestine. Henderson-Hasselbalch approximations explain the direction and size of the change.",
    formula="Acid: S = S0(1+10^(pH-pKa)); Base: S = S0(1+10^(pKa-pH))",
    steps=["Choose acid or base", "Set pKa and intrinsic solubility", "Compute a pH-solubility table", "Identify the low-solubility region"],
    preview=[1+10**(abs(7-i*0.4)) for i in range(25)],
    deps=NUMPY,
    usecases=[
        ("Weak base", "A basic compound dissolves in the stomach.", "The model predicts a sharp drop as pH rises."),
        ("Weak acid", "An acidic compound dissolves better in the intestine.", "The opposite pH trend appears."),
        ("Formulation pH", "A liquid formulation has a adjustable pH.", "A pH-solubility curve guides buffer selection."),
        ("Precipitation risk", "A drug dissolves then precipitates downstream.", "The profile flags the pH region where solubility collapses."),
    ],
    core='''"""Henderson-Hasselbalch solubility approximation."""
from __future__ import annotations
import numpy as np

def solubility(ph, pka, s0, kind="base"):
    if s0 <= 0: raise ValueError("S0 must be positive")
    kind = kind.lower()
    if kind not in ("acid", "base"): raise ValueError("kind must be acid or base")
    exponent = ph-pka if kind == "acid" else pka-ph
    return s0*(1+10.0**float(np.clip(exponent, -12, 12)))

def profile(ph_values, pka, s0, kind="base"):
    return [float(solubility(p, pka, s0, kind)) for p in ph_values]

def analyze():
    ph = np.linspace(1, 8, 8)
    return {"model": "pH solubility", "pKa": 7.0, "intrinsic_solubility": 0.1,
            "kind": "base", "pH": [round(float(p), 1) for p in ph],
            "solubility_mg_mL": [round(v, 3) for v in profile(ph, 7, 0.1, "base")]}
''',
    tests='''from solubilityph.core import analyze, profile, solubility


def test_base_is_more_soluble_at_low_ph():
    assert solubility(2, 7, 0.1, "base") > solubility(8, 7, 0.1, "base")


def test_acid_is_more_soluble_at_high_ph():
    assert solubility(8, 5, 0.1, "acid") > solubility(2, 5, 0.1, "acid")


def test_profile_length():
    assert len(profile([1, 4, 7], 5, 1)) == 3
''',
))

# 19 -----------------------------------------------------------------------
SPECS.append(dict(
    name="bioequivalence-stats", package="bioequiv",
    title="Bioequivalence Confidence Interval Tool",
    description="Evaluate 80-125% bioequivalence criteria from log-transformed ratio data.",
    why="Bioequivalence decisions depend on confidence intervals around the test/reference ratio, not on a single point estimate.",
    formula="90% CI for geometric mean ratio; acceptance 80.00%-125.00%",
    steps=["Enter log-transformed subject ratios", "Compute mean, SD and standard error", "Build a 90% confidence interval", "Decide against the acceptance range"],
    preview=[100+10*math.sin(i/3) for i in range(25)],
    deps=NUMPY_SCIPY,
    usecases=[
        ("Generic product", "A generic tablet is compared with the reference.", "Both CI limits must lie inside 80-125%."),
        ("Power planning", "A team estimates how many subjects are needed.", "Variability drives the width of the interval."),
        ("High variability", "The CI is too wide despite a good point estimate.", "The tool shows that the study was underpowered."),
        ("Reporting", "A regulator needs the geometric mean ratio.", "The output reports the ratio and both limits."),
    ],
    core='''"""Bioequivalence CI using the log-ratio approach."""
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
''',
    tests='''import numpy as np
from bioequiv.core import analyze, decide, log_ratio_ci


def test_narrow_data_passes():
    logs = np.zeros(20)
    _, low, high = log_ratio_ci(logs)
    assert decide(low, high)


def test_wide_data_fails():
    assert decide(60, 140) is False


def test_analyze_bounds():
    out = analyze()
    assert out["lower_pct"] < out["upper_pct"]
''',
))

# 20 -----------------------------------------------------------------------
SPECS.append(dict(
    name="tox-risk-assessor", package="toxa",
    title="NOAEL-Based Toxicological Risk Assessor",
    description="Derive an acceptable daily intake and margin of safety from toxicity study data.",
    why="Risk assessment converts a NOAEL into a health-based guidance value using uncertainty factors, then compares it with estimated exposure.",
    formula="ADI = NOAEL / UF ; MoS = NOAEL / exposure ; risk = exposure / ADI",
    steps=["Enter NOAEL and uncertainty factor", "Add an exposure estimate", "Compute ADI and margin of safety", "Classify the hazard quotient"],
    preview=[1/(1+i*0.1) for i in range(25)],
    deps=NUMPY,
    usecases=[
        ("Food contaminant", "A NOAEL comes from a feeding study.", "ADI provides a daily intake benchmark."),
        ("Occupational exposure", "Workers are exposed by inhalation.", "The margin of safety shows how far exposure is from the NOAEL."),
        ("Uncertainty factors", "The database is incomplete.", "A larger factor lowers the ADI."),
        ("Mixture screening", "Several compounds share a pathway.", "Hazard quotients can be summed as a screening step."),
    ],
    core='''"""NOAEL based risk assessment helpers."""
from __future__ import annotations

def adi(noael, uncertainty_factor=100):
    if noael <= 0 or uncertainty_factor <= 0: raise ValueError("positive inputs required")
    return noael/uncertainty_factor

def margin_of_safety(noael, exposure):
    if exposure <= 0: raise ValueError("exposure must be positive")
    return noael/exposure

def hazard_quotient(exposure, adi_value):
    if adi_value <= 0: raise ValueError("ADI must be positive")
    return exposure/adi_value

def classify(hq):
    return "acceptable" if hq < 1 else "needs attention"

def analyze():
    noael, uf, exposure = 10.0, 100, 0.05
    adi_value = adi(noael, uf)
    hq = hazard_quotient(exposure, adi_value)
    return {"model": "NOAEL risk assessment", "NOAEL_mg_kg_day": noael,
            "uncertainty_factor": uf, "ADI_mg_kg_day": round(adi_value, 5),
            "exposure_mg_kg_day": exposure, "margin_of_safety": round(margin_of_safety(noael, exposure), 1),
            "hazard_quotient": round(hq, 3), "class": classify(hq)}
''',
    tests='''from toxa.core import adi, analyze, classify, hazard_quotient, margin_of_safety


def test_adi_formula():
    assert abs(adi(10, 100) - 0.1) < 1e-12


def test_margin_and_hq():
    assert margin_of_safety(10, 0.1) == 100
    assert hazard_quotient(0.05, 0.1) == 0.5


def test_classify():
    assert classify(0.5) == "acceptable"
    assert classify(2) == "needs attention"
''',
))
