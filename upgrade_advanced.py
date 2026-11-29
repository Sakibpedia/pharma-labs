"""Add advanced analysis features found in commercial PK/PD suites to all tools."""
from __future__ import annotations

from pathlib import Path

from upgrade_apps import REPOS, ROOT

ADVANCED = r'''"""Advanced analytics shared by every Pharma Labs application.

These are deterministic, inspectable implementations of methods commonly found
in commercial PK/PD and bioanalysis suites: non-compartmental analysis,
multiple-dose superposition, Monte Carlo simulation, bootstrap confidence
intervals, allometric scaling, dose proportionality and assay validation.
"""

from __future__ import annotations

import math
import numpy as np


def _arrays(times, concentrations):
    t = np.asarray(times, dtype=float)
    c = np.asarray(concentrations, dtype=float)
    if t.ndim != 1 or c.ndim != 1 or t.size != c.size or t.size < 2:
        raise ValueError("times and concentrations must be equal-length vectors")
    return t, c


def auc_trapezoidal(times, concentrations):
    t, c = _arrays(times, concentrations)
    return float(np.trapezoid(c, t))


def terminal_half_life(times, concentrations, points=3):
    t, c = _arrays(times, concentrations)
    if points < 2:
        raise ValueError("points must be at least 2")
    start = max(0, t.size - max(points, 2))
    tail_t = t[start:]
    tail_c = c[start:]
    if np.any(tail_c <= 0):
        raise ValueError("terminal concentrations must be positive")
    slope, _ = np.polyfit(tail_t, np.log(tail_c), 1)
    if slope >= 0:
        raise ValueError("terminal phase is not declining")
    return math.log(2) / -slope


def nca(times, concentrations, dose):
    """Non-compartmental analysis summary for a single dose."""
    t, c = _arrays(times, concentrations)
    if dose <= 0:
        raise ValueError("dose must be positive")
    cmax = float(c.max())
    tmax = float(t[int(c.argmax())])
    auc_t = auc_trapezoidal(t, c)
    half_life = terminal_half_life(t, c)
    auc_inf = auc_t + cmax / (math.log(2) / half_life)
    cl = dose / auc_inf
    mrt = auc_t / max(auc_t, 1e-12) * float(np.trapezoid(t * c, t) / auc_t)
    return {
        "Cmax": cmax, "Tmax": tmax, "AUC_0_t": auc_t,
        "AUC_0_inf": auc_inf, "terminal_half_life": half_life,
        "clearance": cl, "apparent_Vd": cl * half_life / math.log(2),
        "MRT": mrt,
    }


def superposition(times, single_times, single_conc, dose, tau, reference_dose=None):
    """Predict multiple-dose concentrations by linear superposition."""
    t, _ = _arrays(times, times)
    st, sc = _arrays(single_times, single_conc)
    scale = dose / reference_dose if reference_dose else 1.0
    result = []
    for time in t:
        total = 0.0
        k = 0
        while k * tau <= time:
            local = time - k * tau
            if local <= st[-1]:
                total += scale * float(np.interp(local, st, sc))
            k += 1
        result.append(total)
    return result


def monte_carlo(base, cv, n=1000, seed=0):
    """Log-normal-ish variability simulation with bounded quantiles."""
    if base <= 0 or cv < 0 or n < 2:
        raise ValueError("base>0, cv>=0, n>=2 required")
    rng = np.random.default_rng(seed)
    values = rng.normal(base, base * cv, int(n))
    values = np.clip(values, 0, None)
    return {
        "mean": float(values.mean()), "sd": float(values.std(ddof=1)),
        "p5": float(np.percentile(values, 5)),
        "p50": float(np.percentile(values, 50)),
        "p95": float(np.percentile(values, 95)),
        "n": int(n),
    }


def bootstrap_ci(values, n=1000, ci=0.9, seed=0):
    """Percentile bootstrap confidence interval for the mean."""
    x = np.asarray(values, dtype=float)
    if x.size < 2:
        raise ValueError("need at least two values")
    rng = np.random.default_rng(seed)
    draws = rng.choice(x, size=(int(n), x.size), replace=True).mean(axis=1)
    lower = (1 - ci) / 2 * 100
    upper = 100 - lower
    return {"mean": float(x.mean()),
            "lower": float(np.percentile(draws, lower)),
            "upper": float(np.percentile(draws, upper)),
            "ci": ci}


def allometric(y_ref, weight_ref, weight, exponent=0.75):
    if weight_ref <= 0 or weight <= 0:
        raise ValueError("weights must be positive")
    return y_ref * (weight / weight_ref) ** exponent


def dose_proportionality(doses, measures):
    d = np.asarray(doses, float); m = np.asarray(measures, float)
    if d.size < 2 or d.size != m.size or np.any(d <= 0) or np.any(m <= 0):
        raise ValueError("need positive paired observations")
    slope, intercept = np.polyfit(np.log(d), np.log(m), 1)
    return {"exponent": float(slope), "multiplier": float(np.exp(intercept)),
            "interpretation": "dose-proportional" if 0.8 <= slope <= 1.2 else "non-proportional"}


def assay_validation(measured, nominal):
    a = np.asarray(measured, float); b = np.asarray(nominal, float)
    if a.size != b.size or b.size == 0 or np.any(b == 0):
        raise ValueError("paired non-zero nominal values required")
    pct = (a - b) / b * 100
    return {"bias_pct": float(pct.mean()),
            "accuracy_pct": float(100 - np.abs(pct).mean()),
            "precision_cv_pct": float(np.std(pct, ddof=1) / abs(pct.mean()) * 100)
            if pct.size > 1 and pct.mean() != 0 else 0.0}
'''

COMMANDS = r'''
def _numlist(text):
    return [float(item) for item in str(text).split(",") if item.strip()]


def cmd_nca(args):
    from .advanced import nca
    _write_json(nca(_numlist(args.times), _numlist(args.conc), args.dose), args.json)


def cmd_simulate(args):
    from .advanced import monte_carlo
    _write_json(monte_carlo(args.base, args.cv, args.n, args.seed), args.json)


def cmd_bootstrap(args):
    from .advanced import bootstrap_ci
    _write_json(bootstrap_ci(_numlist(args.values), args.n, args.ci, args.seed), args.json)


def cmd_scale(args):
    from .advanced import allometric
    value = allometric(args.ref, args.weight_ref, args.weight, args.exponent)
    _write_json({"model": "allometric scaling", "reference": args.ref,
                 "result": round(value, 4)}, args.json)


def cmd_proportionality(args):
    from .advanced import dose_proportionality
    _write_json(dose_proportionality(_numlist(args.doses), _numlist(args.values)), args.json)


def cmd_validate(args):
    from .advanced import assay_validation
    _write_json(assay_validation(_numlist(args.measured), _numlist(args.nominal)), args.json)

'''

PARSER = r'''
    p = sub.add_parser("nca", help="Non-compartmental analysis from time/concentration data")
    p.add_argument("--times", required=True, help="Comma-separated time points")
    p.add_argument("--conc", required=True, help="Comma-separated concentrations")
    p.add_argument("--dose", type=float, required=True, help="Administered dose")
    p.add_argument("--json", help="Write JSON result")
    p.set_defaults(func=cmd_nca)

    p = sub.add_parser("simulate", help="Monte Carlo variability simulation")
    p.add_argument("--base", type=float, required=True)
    p.add_argument("--cv", type=float, required=True)
    p.add_argument("--n", type=int, default=1000)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--json", help="Write JSON result")
    p.set_defaults(func=cmd_simulate)

    p = sub.add_parser("bootstrap", help="Bootstrap confidence interval for a mean")
    p.add_argument("--values", required=True, help="Comma-separated values")
    p.add_argument("--n", type=int, default=1000)
    p.add_argument("--ci", type=float, default=0.9)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--json", help="Write JSON result")
    p.set_defaults(func=cmd_bootstrap)

    p = sub.add_parser("scale", help="Allometric scaling")
    p.add_argument("--ref", type=float, required=True)
    p.add_argument("--weight-ref", type=float, required=True)
    p.add_argument("--weight", type=float, required=True)
    p.add_argument("--exponent", type=float, default=0.75)
    p.add_argument("--json", help="Write JSON result")
    p.set_defaults(func=cmd_scale)

    p = sub.add_parser("proportionality", help="Dose proportionality power model")
    p.add_argument("--doses", required=True)
    p.add_argument("--values", required=True)
    p.add_argument("--json", help="Write JSON result")
    p.set_defaults(func=cmd_proportionality)

    p = sub.add_parser("validate", help="Assay accuracy and precision summary")
    p.add_argument("--measured", required=True)
    p.add_argument("--nominal", required=True)
    p.add_argument("--json", help="Write JSON result")
    p.set_defaults(func=cmd_validate)

'''

TESTS = r'''
def test_nca_command(capsys):
    assert main(["nca", "--times", "0,1,2,4", "--conc", "0,50,30,10",
                 "--dose", "100"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["Cmax"] == 50


def test_simulate_command(capsys):
    assert main(["simulate", "--base", "100", "--cv", "0.2", "--n", "100"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["n"] == 100


def test_bootstrap_command(capsys):
    assert main(["bootstrap", "--values", "1,2,3,4", "--n", "100"]) == 0
    assert "lower" in json.loads(capsys.readouterr().out)


def test_scale_proportionality_validate(capsys):
    assert main(["scale", "--ref", "10", "--weight-ref", "70", "--weight", "100"]) == 0
    capsys.readouterr()
    assert main(["proportionality", "--doses", "10,20", "--values", "5,10"]) == 0
    capsys.readouterr()
    assert main(["validate", "--measured", "9,19", "--nominal", "10,20"]) == 0
    assert "accuracy_pct" in json.loads(capsys.readouterr().out)
'''


def main():
    for name, package in REPOS:
        repo = ROOT / name
        pkg = repo / package
        if not pkg.exists():
            continue
        (pkg / "advanced.py").write_text(ADVANCED, encoding="utf-8")
        app_path = pkg / "app.py"
        text = app_path.read_text(encoding="utf-8")
        old_registry = ('def _functions():\n'
                        '    return {n: obj for n, obj in vars(core).items()\n'
                        '            if inspect.isfunction(obj) and not n.startswith("_")\n'
                        '            and obj.__module__ == core.__name__}')
        new_registry = '''def _functions():
    registry = {n: obj for n, obj in vars(core).items()
                if inspect.isfunction(obj) and not n.startswith("_")
                and obj.__module__ == core.__name__}
    try:
        from . import advanced
        registry.update({n: obj for n, obj in vars(advanced).items()
                         if inspect.isfunction(obj) and not n.startswith("_")
                         and obj.__module__ == advanced.__name__})
    except Exception:
        pass
    return registry'''
        if old_registry in text:
            text = text.replace(old_registry, new_registry, 1)
        if "def cmd_nca" not in text:
            text = text.replace("\ndef cmd_about(args):", COMMANDS + "\ndef cmd_about(args):", 1)
        if 'sub.add_parser("nca"' not in text:
            text = text.replace(
                '    sub.add_parser("about", help="Author, licence and scope")',
                PARSER + '    sub.add_parser("about", help="Author, licence and scope")', 1)
        app_path.write_text(text, encoding="utf-8")

        guide = repo / "docs" / "CLI_GUIDE.md"
        guide_text = guide.read_text(encoding="utf-8")
        if "nca" not in guide_text:
            guide_text = guide_text.replace(
                "| `about`, `version` | Provenance and version |\n\n",
                "| `nca --times ... --conc ... --dose ...` | Non-compartmental analysis |\n"
                "| `simulate --base ... --cv ...` | Monte Carlo simulation |\n"
                "| `bootstrap --values ...` | Bootstrap confidence interval |\n"
                "| `scale --ref ... --weight ...` | Allometric scaling |\n"
                "| `proportionality --doses ... --values ...` | Dose proportionality |\n"
                "| `validate --measured ... --nominal ...` | Assay validation |\n"
                "| `about`, `version` | Provenance and version |\n\n")
            guide.write_text(guide_text, encoding="utf-8")

        test_path = repo / "tests" / "test_app.py"
        test_text = test_path.read_text(encoding="utf-8")
        if "def test_nca_command" not in test_text:
            test_path.write_text(test_text + TESTS, encoding="utf-8")
        print("advanced", name)


if __name__ == "__main__":
    main()
