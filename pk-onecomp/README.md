# pk-onecomp

Simulate one-compartment IV bolus kinetics, half-life, AUC and clearance.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

A first PK model every scientist should be able to reproduce. It turns dose, volume and elimination rate into a full concentration-time curve and core derived parameters.

## Model / method

`C(t) = (D / V) * exp(-k * t); t1/2 = ln2 / k; AUC = D / CL`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from pkone import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\pk-onecomp\pk-onecomp.exe --json result.json
```

## Visuals

- Diagram: `docs/images/pk-onecomp-workflow.svg`
- Demo video: `docs/videos/pk-onecomp-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\pk-onecomp.exe --help
.\pk-onecomp.exe functions
.\pk-onecomp.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
