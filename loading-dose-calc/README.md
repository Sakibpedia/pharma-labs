# loading-dose-calc

Compute loading and maintenance doses from target concentration, volume and clearance.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

A loading dose fills the volume of distribution quickly; a maintenance dose replaces what is cleared. Confusing the two causes under- or over-dosing.

## Model / method

`LD = Ctarget * Vd / F ; MD = Ctarget * CL * tau / F`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from loadingdose import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\loading-dose-calc\loading-dose-calc.exe --json result.json
```

## Visuals

- Diagram: `docs/images/loading-dose-calc-workflow.svg`
- Demo video: `docs/videos/loading-dose-calc-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\loading-dose-calc.exe --help
.\loading-dose-calc.exe functions
.\loading-dose-calc.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
