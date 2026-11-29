"""Specifications for tools 1-10."""
import math
import numpy as np

NUMPY = "'numpy'"
NUMPY_SCIPY = "'numpy', 'scipy'"

SPECS = []

# 1 ------------------------------------------------------------------------
SPECS.append(dict(
    name="pk-onecomp", package="pkone",
    title="One-Compartment IV Bolus Analyzer",
    description="Simulate one-compartment IV bolus kinetics, half-life, AUC and clearance.",
    why="A first PK model every scientist should be able to reproduce. It turns dose, volume and elimination rate into a full concentration-time curve and core derived parameters.",
    formula="C(t) = (D / V) * exp(-k * t); t1/2 = ln2 / k; AUC = D / CL",
    steps=["Enter dose, volume of distribution and elimination rate", "Generate the concentration-time curve", "Compute half-life, clearance and AUC", "Export a table and a summary"],
    preview=[100 * math.exp(-0.23 * t) for t in range(25)],
    deps=NUMPY,
    usecases=[
        ("Teaching PK basics", "A student needs to see how dose and volume set the starting concentration.", "Doubling dose doubles C(0) and AUC; changing V changes C(0) but not AUC."),
        ("First-in-human planning", "An early study team explores a 100 mg IV dose before measuring any data.", "The model gives a hypothesis curve to compare with observed samples."),
        ("Half-life estimation", "A lab has a single elimination rate from a pilot study.", "t1/2 = 0.693/k gives the expected sampling window."),
        ("Exposure comparison", "Two doses are compared at the same clearance.", "AUC scales linearly with dose in a one-compartment linear model."),
    ],
    core='''"""One-compartment IV bolus pharmacokinetics."""
from __future__ import annotations
import math
import numpy as np

def concentration(t, dose, volume, k):
    if volume <= 0 or k < 0:
        raise ValueError("volume must be positive and k non-negative")
    return dose / volume * np.exp(-k * np.asarray(t, dtype=float))

def half_life(k):
    if k <= 0: return float("inf")
    return math.log(2) / k

def clearance(k, volume):
    return k * volume

def auc(dose, cl):
    if cl <= 0: raise ValueError("clearance must be positive")
    return dose / cl

def analyze():
    dose, volume, k = 100.0, 50.0, 0.23
    times = np.linspace(0, 24, 25)
    conc = concentration(times, dose, volume, k)
    cl = clearance(k, volume)
    return {"model": "one-compartment IV bolus", "dose_mg": dose, "volume_L": volume,
            "k_per_h": k, "c0": float(conc[0]), "half_life_h": half_life(k),
            "clearance_L_per_h": cl, "auc_mg_h_per_L": auc(dose, cl),
            "curve": [round(float(v), 4) for v in conc]}
''',
    tests='''import math
from pkone.core import analyze, auc, concentration, half_life


def test_concentration_starts_at_dose_over_volume():
    assert abs(float(concentration(0, 100, 50, 0.2)) - 2.0) < 1e-12


def test_half_life_and_auc():
    assert abs(half_life(0.1) - math.log(2) / 0.1) < 1e-12
    assert auc(100, 5) == 20


def test_analyze_shape():
    out = analyze()
    assert len(out["curve"]) == 25 and out["c0"] == 2.0
''',
))

# 2 ------------------------------------------------------------------------
SPECS.append(dict(
    name="pk-twocomp", package="pktwo",
    title="Two-Compartment Distribution Model",
    description="Model central and peripheral compartments with distribution and elimination rates.",
    why="Many drugs show a fast distribution phase followed by a slower elimination phase. A two-compartment model captures the biphasic decline that a one-compartment model misses.",
    formula="dA1/dt = -(k12+k10)A1 + k21A2 ; dA2/dt = k12A1 - k21A2",
    steps=["Set microconstants k10, k12, k21", "Solve the two-compartment system", "Read central and peripheral concentrations", "Inspect the biphasic curve"],
    preview=[60 * math.exp(-0.5*t) + 40 * math.exp(-0.06*t) for t in range(30)],
    deps=NUMPY_SCIPY,
    usecases=[
        ("Biphasic concentration data", "A plot shows a steep early drop then a slow tail.", "The model separates distribution from elimination phases."),
        ("Sampling schedule design", "A team must choose late time points.", "The terminal slope suggests when to sample for an accurate half-life."),
        ("Loading dose reasoning", "The central compartment falls quickly after IV injection.", "Distribution away from plasma explains why plasma levels drop before elimination."),
        ("Model comparison", "A one-compartment fit leaves systematic residuals.", "A two-compartment fit can be compared against the same dataset."),
    ],
    core='''"""Two-compartment IV bolus model."""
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
''',
    tests='''import math
from pktwo.core import amounts, analyze, terminal_half_life


def test_mass_is_conserved_without_elimination():
    a = amounts([0, 1, 5], 100, 0.0, 0.3, 0.1)
    assert all(abs(row.sum() - 100) < 1e-6 for row in a)


def test_terminal_half_life_positive():
    assert terminal_half_life(0.1, 0.2, 0.1) > 0


def test_analyze_contains_phase_data():
    out = analyze()
    assert len(out["amounts_central"]) == 4
''',
))

# 3 ------------------------------------------------------------------------
SPECS.append(dict(
    name="pk-oral-absorption", package="pkoral",
    title="Oral Absorption and Bateman Curve",
    description="Estimate Cmax, Tmax and exposure for first-order oral absorption.",
    why="Oral dosing adds an absorption step. The Bateman equation shows why a dose can peak later and lower than the same dose given intravenously.",
    formula="C(t) = F*D*ka / (V*(ka-ke)) * (exp(-ke*t) - exp(-ka*t))",
    steps=["Set bioavailability, dose, ka and ke", "Find Tmax analytically", "Compute Cmax and AUC", "Plot the absorption curve"],
    preview=[(1.0*100*1.2/(50*(1.2-0.15)))*(math.exp(-0.15*t)-math.exp(-1.2*t)) for t in range(30)],
    deps=NUMPY,
    usecases=[
        ("Formulation comparison", "Two formulations have different absorption rates.", "A faster ka raises Cmax and shortens Tmax with the same AUC."),
        ("Food-effect study", "Food slows absorption of a compound.", "The model predicts a lower, later peak."),
        ("Dosing frequency", "A team wonders whether twice-daily dosing is feasible.", "Tmax and half-life together indicate accumulation risk."),
        ("Bioavailability check", "Only part of the dose reaches circulation.", "F scales the entire curve and AUC proportionally."),
    ],
    core='''"""First-order oral absorption (Bateman function)."""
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
''',
    tests='''import math
from pkoral.core import analyze, auc, cmax, concentration, tmax


def test_tmax_formula():
    assert abs(tmax(1.2, 0.15) - math.log(1.2/0.15)/(1.2-0.15)) < 1e-12


def test_cmax_matches_curve():
    assert abs(cmax(100, 50, 1.2, 0.15) - float(concentration(tmax(1.2,0.15),100,50,1.2,0.15))) < 1e-9


def test_auc_scales_with_f():
    assert abs(auc(100, 10, 0.5) - 5) < 1e-12
''',
))

# 4 ------------------------------------------------------------------------
SPECS.append(dict(
    name="dose-interval-designer", package="doseinterval",
    title="Therapeutic Window Interval Designer",
    description="Choose a dosing interval that keeps concentrations inside a target window.",
    why="Dosing too rarely drops below the minimum effective concentration; dosing too often risks toxicity. This tool derives an interval from the window and elimination rate.",
    formula="tau = ln(Cmax_target / Cmin_target) / ke",
    steps=["Define minimum and maximum target concentrations", "Supply the elimination rate", "Compute the interval and dose", "Check accumulation assumptions"],
    preview=[50*math.exp(-0.12*t) for t in range(24)],
    deps=NUMPY,
    usecases=[
        ("Narrow therapeutic index", "A drug has a small gap between effective and toxic levels.", "The interval keeps the peak-to-trough ratio inside that gap."),
        ("Renal impairment scenario", "Elimination slows, so the interval lengthens.", "The model shows how much extra time is needed."),
        ("Once-daily check", "A team wants a 24-hour schedule.", "Compare the required tau with 24 hours; extend or split the dose."),
        ("Loading nuance", "A rapid target concentration is needed.", "A loading dose reaches the window immediately; tau maintains it."),
    ],
    core='''"""Dosing interval design from a therapeutic window."""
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
''',
    tests='''import math
from doseinterval.core import analyze, interval, maintenance_dose


def test_interval_formula():
    assert abs(interval(20, 5, 0.15) - math.log(4)/0.15) < 1e-12


def test_invalid_window_raises():
    try: interval(5, 20, 0.1)
    except ValueError: return
    raise AssertionError("expected ValueError")


def test_dose_positive():
    assert maintenance_dose(20, 5, 0.15, 40) > 0
''',
))

# 5 ------------------------------------------------------------------------
SPECS.append(dict(
    name="loading-dose-calc", package="loadingdose",
    title="Loading and Maintenance Dose Calculator",
    description="Compute loading and maintenance doses from target concentration, volume and clearance.",
    why="A loading dose fills the volume of distribution quickly; a maintenance dose replaces what is cleared. Confusing the two causes under- or over-dosing.",
    formula="LD = Ctarget * Vd / F ; MD = Ctarget * CL * tau / F",
    steps=["Set target concentration", "Supply Vd, CL, F and interval", "Compute loading and maintenance doses", "Review units and assumptions"],
    preview=[80*math.exp(-0.1*t) for t in range(24)],
    deps=NUMPY,
    usecases=[
        ("Rapid onset", "A serious infection needs immediate levels.", "The loading dose reaches target without waiting four half-lives."),
        ("Chronic therapy", "A drug is taken long term.", "The maintenance dose equals the amount cleared each interval."),
        ("Bioavailability change", "Switching from IV to oral.", "F scales both doses upward when oral absorption is incomplete."),
        ("Obesity or oedema", "Volume of distribution changes.", "A larger Vd raises the loading dose but not the maintenance dose."),
    ],
    core='''"""Loading and maintenance dose calculations."""
from __future__ import annotations

def loading_dose(target, volume, f=1.0):
    if volume <= 0 or f <= 0: raise ValueError("volume and F must be positive")
    return target*volume/f

def maintenance_dose(target, clearance, tau, f=1.0):
    if clearance <= 0 or tau <= 0 or f <= 0: raise ValueError("inputs must be positive")
    return target*clearance*tau/f

def time_to_target(ke, fraction=0.9):
    import math
    return -math.log(1-fraction)/ke

def analyze():
    target, v, cl, tau, f = 12.0, 60.0, 9.0, 12.0, 0.8
    return {"model": "loading and maintenance", "target_mg_L": target,
            "loading_dose_mg": round(loading_dose(target, v, f), 2),
            "maintenance_dose_mg": round(maintenance_dose(target, cl, tau, f), 2),
            "tau_h": tau, "time_to_90pct_without_load_h": round(time_to_target(0.15), 2)}
''',
    tests='''from loadingdose.core import analyze, loading_dose, maintenance_dose


def test_loading_dose_formula():
    assert loading_dose(10, 50) == 500


def test_maintenance_accounts_for_f():
    assert maintenance_dose(10, 5, 12, 0.5) == 1200


def test_analyze_keys():
    assert "loading_dose_mg" in analyze()
''',
))

# 6 ------------------------------------------------------------------------
SPECS.append(dict(
    name="renal-dose-adjuster", package="renaldose",
    title="Renal Function Dose Adjuster",
    description="Estimate creatinine clearance and scale doses for reduced renal function.",
    why="Renal impairment reduces elimination of many drugs. Cockcroft-Gault remains widely used in dosage guidance, so a transparent calculator is useful.",
    formula="CrCl = (140-age)*weight/(72*SCr) * 0.85 (female); dose = normal * CrCl/90",
    steps=["Enter age, weight, serum creatinine and sex factor", "Compute creatinine clearance", "Apply a capped dose fraction", "Compare with interval extension"],
    preview=[100*(0.3+0.7*i/12) for i in range(24)],
    deps=NUMPY,
    usecases=[
        ("Elderly patient", "Age and muscle mass reduce creatinine generation.", "Estimated CrCl falls and the dose fraction drops."),
        ("Acute kidney injury", "Serum creatinine rises quickly.", "Repeated estimates show how the dose should change over days."),
        ("Extended-interval dosing", "A team prefers to keep the dose and lengthen the interval.", "The tool reports an interval multiplier as an alternative."),
        ("Dialysis consideration", "Very low CrCl falls outside the formula's useful range.", "The output flags that a specialist decision is required."),
    ],
    core='''"""Cockcroft-Gault renal dose adjustment (educational)."""
from __future__ import annotations

def cockcroft_gault(age, weight_kg, serum_creatinine, female=False):
    if age <= 0 or weight_kg <= 0 or serum_creatinine <= 0:
        raise ValueError("inputs must be positive")
    value = (140-age)*weight_kg/(72*serum_creatinine)
    return value*0.85 if female else value

def dose_fraction(crcl, reference=90.0):
    if crcl <= 0: raise ValueError("CrCl must be positive")
    return min(1.0, max(0.1, crcl/reference))

def adjusted_dose(normal_dose, crcl):
    return normal_dose*dose_fraction(crcl)

def analyze():
    crcl = cockcroft_gault(72, 68, 1.4, female=True)
    return {"model": "Cockcroft-Gault renal adjustment", "crcl_mL_min": round(crcl, 2),
            "dose_fraction": round(dose_fraction(crcl), 3),
            "adjusted_dose_mg": round(adjusted_dose(500, crcl), 2),
            "interval_multiplier": round(1/dose_fraction(crcl), 2)}
''',
    tests='''from renaldose.core import adjusted_dose, analyze, cockcroft_gault, dose_fraction


def test_cockcroft_gault_female_factor():
    male = cockcroft_gault(60, 70, 1.0, False)
    female = cockcroft_gault(60, 70, 1.0, True)
    assert abs(female/male - 0.85) < 1e-12


def test_fraction_is_capped():
    assert dose_fraction(200) == 1.0


def test_adjusted_dose_positive():
    assert adjusted_dose(500, 30) > 0
''',
))

# 7 ------------------------------------------------------------------------
SPECS.append(dict(
    name="hepatic-clearance-model", package="hepaticcl",
    title="Hepatic Clearance Well-Stirred Model",
    description="Estimate hepatic extraction and clearance from blood flow, free fraction and intrinsic clearance.",
    why="The well-stirred model explains why low-extraction drugs respond to enzyme changes while high-extraction drugs respond to liver blood flow.",
    formula="CLh = Qh * fu * CLint / (Qh + fu * CLint); ER = CLh / Qh",
    steps=["Set hepatic blood flow and free fraction", "Supply intrinsic clearance", "Compute CLh and extraction ratio", "Classify the limitation"],
    preview=[50*i/(10+i) for i in range(1, 26)],
    deps=NUMPY,
    usecases=[
        ("Low-extraction drug", "CLint is small relative to blood flow.", "Clearance is roughly fu times CLint and sensitive to enzyme inhibition."),
        ("High-extraction drug", "CLint is large relative to flow.", "Clearance approaches liver blood flow and is flow-limited."),
        ("Protein binding change", "Displacement raises fu.", "For low-extraction drugs, free clearance rises proportionally."),
        ("Hepatic impairment", "Blood flow or intrinsic clearance falls.", "The model quantifies which parameter dominates."),
    ],
    core='''"""Well-stirred hepatic clearance model."""
from __future__ import annotations

def hepatic_clearance(qh, fu, clint):
    if qh <= 0 or not (0 < fu <= 1) or clint <= 0:
        raise ValueError("Qh>0, 0<fu<=1, CLint>0 required")
    return qh*fu*clint/(qh+fu*clint)

def extraction_ratio(qh, fu, clint):
    return hepatic_clearance(qh, fu, clint)/qh

def classify(er):
    return "high extraction" if er > 0.7 else ("low extraction" if er < 0.3 else "intermediate")

def analyze():
    qh, fu, clint = 90.0, 0.1, 100.0
    cl = hepatic_clearance(qh, fu, clint)
    er = extraction_ratio(qh, fu, clint)
    return {"model": "well-stirred hepatic clearance", "Qh_L_h": qh, "fu": fu,
            "CLint_L_h": clint, "CLh_L_h": round(cl, 3), "extraction_ratio": round(er, 3),
            "class": classify(er)}
''',
    tests='''from hepaticcl.core import analyze, classify, extraction_ratio, hepatic_clearance


def test_high_extraction_approaches_flow():
    assert hepatic_clearance(90, 1, 100000) > 89


def test_low_extraction_approaches_fu_clint():
    assert abs(hepatic_clearance(1000, 0.1, 1) - 0.0999) < 0.001


def test_classify():
    assert classify(0.8) == "high extraction"
''',
))

# 8 ------------------------------------------------------------------------
SPECS.append(dict(
    name="protein-binding-calc", package="proteinbind",
    title="Protein Binding and Distribution Calculator",
    description="Compute free fraction and its effect on apparent volume of distribution.",
    why="Only unbound drug crosses membranes and interacts with targets. Small changes in binding can shift free concentration and apparent Vd.",
    formula="fu = 1/(1 + Ka*P); Vd = Vp + (fu/fu_t) * Vt",
    steps=["Set association constant and protein level", "Compute free fraction", "Estimate Vd shift", "Interpret free concentration"],
    preview=[1/(1+0.5*i) for i in range(1, 26)],
    deps=NUMPY,
    usecases=[
        ("Displacement interaction", "A second drug displaces the first from albumin.", "Free fraction rises; total concentration may fall while free concentration rises."),
        ("Hypoalbuminaemia", "Protein levels are low.", "The model predicts a larger free fraction."),
        ("Vd interpretation", "A drug has a large apparent Vd.", "Strong tissue binding, not just low plasma binding, can explain it."),
        ("Assay planning", "Only total drug was measured.", "Free fraction is needed to compare with in vitro potency."),
    ],
    core='''"""Plasma protein binding and distribution helpers."""
from __future__ import annotations

def free_fraction(ka, protein):
    if ka <= 0 or protein <= 0: raise ValueError("inputs must be positive")
    return 1/(1+ka*protein)

def apparent_vd(vp, vt, fu, fu_t=0.5):
    if fu_t <= 0: raise ValueError("fu_t must be positive")
    return vp + (fu/fu_t)*vt

def free_concentration(total, fu):
    return total*fu

def analyze():
    fu = free_fraction(0.8, 1.0)
    return {"model": "protein binding", "association_Ka": 0.8, "protein": 1.0,
            "fu": round(fu, 4), "apparent_Vd_L": round(apparent_vd(5, 40, fu), 2),
            "free_conc_at_total_10": round(free_concentration(10, fu), 3)}
''',
    tests='''from proteinbind.core import analyze, apparent_vd, free_fraction


def test_free_fraction_below_one():
    assert 0 < free_fraction(0.8, 1.0) < 1


def test_vd_increases_with_fu():
    assert apparent_vd(5, 40, 0.5) < apparent_vd(5, 40, 0.8)


def test_analyze_keys():
    assert "fu" in analyze()
''',
))

# 9 ------------------------------------------------------------------------
SPECS.append(dict(
    name="ic50-analyzer", package="ic50",
    title="Dose-Response and IC50 Fitter",
    description="Fit a four-parameter Hill curve to dose-response data and estimate IC50 or EC50.",
    why="IC50 is only meaningful when the slope and asymptotes are estimated. A fit is more reliable than reading a single crossing point off a plot.",
    formula="Y = bottom + (top-bottom) / (1 + (IC50/X)^hill)",
    steps=["Supply concentrations and responses", "Fit the Hill equation", "Report IC50, slope and asymptotes", "Plot the fitted curve"],
    preview=[100/(1+(math.exp(0.4*(3-i)))**1.2) for i in range(24)],
    deps=NUMPY_SCIPY,
    usecases=[
        ("Enzyme inhibitor screen", "A compound series is tested at eight concentrations.", "The fit gives comparable IC50 values across compounds."),
        ("Potency shift", "A mutation changes the response curve.", "Compare IC50 and Hill slope, not just one point."),
        ("Assay quality", "The bottom asymptote does not reach zero.", "A fitted bottom parameter prevents biased IC50 estimates."),
        ("Partial agonist", "Maximum response is below the reference.", "The top parameter quantifies efficacy separately from potency."),
    ],
    core='''"""Four-parameter logistic dose-response fitter."""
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
''',
    tests='''import numpy as np
from ic50.core import analyze, fit, hill


def test_hill_at_ic50_is_midpoint():
    assert abs(hill(8, 0, 100, 8, 1) - 50) < 1e-9


def test_fit_recovers_ic50():
    x = np.array([0.1, 0.3, 1, 3, 10, 30, 100])
    y = hill(x, 5, 95, 8, 1.3)
    result = fit(x, y)
    assert abs(result["ic50"] - 8) < 0.5


def test_analyze_has_fit():
    assert "ic50" in analyze()["fit"]
''',
))

# 10 -----------------------------------------------------------------------
SPECS.append(dict(
    name="bliss-synergy", package="bliss",
    title="Bliss Independence Combination Analyzer",
    description="Quantify combination effects against the Bliss independence expectation.",
    why="Bliss independence assumes two agents act independently. Comparing observed effect with the expected product reveals synergy or antagonism.",
    formula="E_expected = E1 + E2 - E1*E2 ; score = E_observed - E_expected",
    steps=["Enter single-agent fractional effects", "Enter observed combination effect", "Compute expected effect and score", "Classify interaction"],
    preview=[0.2+0.5*(i/24) for i in range(25)],
    deps=NUMPY,
    usecases=[
        ("Antiviral combination", "Two drugs target different steps.", "A positive score suggests more killing than independent action."),
        ("Antagonism check", "One drug reduces the effect of another.", "A negative score flags antagonism for follow-up."),
        ("Screen triage", "Hundreds of pairs are tested.", "A single score lets teams rank pairs for confirmation."),
        ("Dose matrix", "Several dose pairs are available.", "The score can be mapped across the matrix."),
    ],
    core='''"""Bliss independence combination analysis."""
from __future__ import annotations

def expected(e1, e2):
    for value in (e1, e2):
        if not 0 <= value <= 1: raise ValueError("effects must be fractions 0..1")
    return e1 + e2 - e1*e2

def synergy_score(e1, e2, observed):
    if not 0 <= observed <= 1: raise ValueError("observed must be a fraction 0..1")
    return observed - expected(e1, e2)

def classify(score, tolerance=0.05):
    if score > tolerance: return "synergy"
    if score < -tolerance: return "antagonism"
    return "additive"

def analyze():
    e1, e2, observed = 0.4, 0.3, 0.8
    score = synergy_score(e1, e2, observed)
    return {"model": "Bliss independence", "e1": e1, "e2": e2,
            "expected": round(expected(e1, e2), 4), "observed": observed,
            "score": round(score, 4), "class": classify(score)}
''',
    tests='''from bliss.core import analyze, classify, expected, synergy_score


def test_expected_formula():
    assert abs(expected(0.5, 0.5) - 0.75) < 1e-12


def test_synergy_and_antagonism():
    assert classify(0.2) == "synergy"
    assert classify(-0.2) == "antagonism"


def test_analyze():
    assert analyze()["class"] == "synergy"
''',
))
