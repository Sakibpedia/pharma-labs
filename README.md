# Pharma Labs — 20 analytical tools

Author: S M Nazmuz Sakib <sakibpedia@gmail.com>  
Copyright © 2026 S M Nazmuz Sakib. MIT licensed.

Research and teaching software only — not a medical device.

| # | Repository | Purpose |
|---|------------|---------|
| 1 | [pk-onecomp](pk-onecomp) | Simulate one-compartment IV bolus kinetics, half-life, AUC and clearance. |
| 2 | [pk-twocomp](pk-twocomp) | Model central and peripheral compartments with distribution and elimination rates. |
| 3 | [pk-oral-absorption](pk-oral-absorption) | Estimate Cmax, Tmax and exposure for first-order oral absorption. |
| 4 | [dose-interval-designer](dose-interval-designer) | Choose a dosing interval that keeps concentrations inside a target window. |
| 5 | [loading-dose-calc](loading-dose-calc) | Compute loading and maintenance doses from target concentration, volume and clearance. |
| 6 | [renal-dose-adjuster](renal-dose-adjuster) | Estimate creatinine clearance and scale doses for reduced renal function. |
| 7 | [hepatic-clearance-model](hepatic-clearance-model) | Estimate hepatic extraction and clearance from blood flow, free fraction and intrinsic clearance. |
| 8 | [protein-binding-calc](protein-binding-calc) | Compute free fraction and its effect on apparent volume of distribution. |
| 9 | [ic50-analyzer](ic50-analyzer) | Fit a four-parameter Hill curve to dose-response data and estimate IC50 or EC50. |
| 10 | [bliss-synergy](bliss-synergy) | Quantify combination effects against the Bliss independence expectation. |
| 11 | [loewe-synergy](loewe-synergy) | Compute a combination index using the Loewe additivity reference model. |
| 12 | [hill-simulator](hill-simulator) | Explore cooperativity, threshold behaviour and receptor occupancy with Hill curves. |
| 13 | [enzyme-inhibition](enzyme-inhibition) | Distinguish competitive, non-competitive and uncompetitive inhibition from rate data. |
| 14 | [metabolic-stability](metabolic-stability) | Estimate in vitro half-life, intrinsic clearance and hepatic scaling. |
| 15 | [ddi-interaction-scorer](ddi-interaction-scorer) | Score drug-drug interaction risk from inhibitor potency, exposure and induction signals. |
| 16 | [qt-prolongation-risk](qt-prolongation-risk) | Estimate a safety margin from hERG potency and unbound plasma concentration. |
| 17 | [formulation-dissolution](formulation-dissolution) | Model drug release with Noyes-Whitney and Higuchi approximations. |
| 18 | [solubility-ph-predictor](solubility-ph-predictor) | Predict how pH changes the solubility of weak acids and weak bases. |
| 19 | [bioequivalence-stats](bioequivalence-stats) | Evaluate 80-125% bioequivalence criteria from log-transformed ratio data. |
| 20 | [tox-risk-assessor](tox-risk-assessor) | Derive an acceptable daily intake and margin of safety from toxicity study data. |

## Each repository is a full application

Every tool ships with a rich CLI (eight commands), CSV batch processing, JSON
job files, HTML reporting, logging, sample data, a detailed use-case guide, an
SVG workflow diagram, a demo MP4 and a Windows `.exe`.

```powershell
.\dist\pk-onecomp\pk-onecomp.exe --help
.\dist\pk-onecomp\pk-onecomp.exe functions
.\dist\pk-onecomp\pk-onecomp.exe demo --json result.json
.\dist\pk-onecomp\pk-onecomp.exe batch --input sample_data.csv --output results.csv
.\dist\pk-onecomp\pk-onecomp.exe report --result result.json --html report.html
```

Verification: 20 repositories, 300 tests (15 per repo), all passing.
Each app exposes 17 commands, including NCA, Monte Carlo simulation,
bootstrap confidence intervals, allometric scaling, dose proportionality
and assay validation.

Browse everything in [docs/gallery.html](docs/gallery.html), or run
`.\LAUNCH.ps1` to list and launch an application.

## Build Windows executables

```powershell
python build_exes.py
```

Each repo contains README.md, docs/USE_CASES.md, an SVG workflow diagram
and a short MP4 demo under docs/.
