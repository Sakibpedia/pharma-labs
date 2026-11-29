# renal-dose-adjuster

Estimate creatinine clearance and scale doses for reduced renal function.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Renal impairment reduces elimination of many drugs. Cockcroft-Gault remains widely used in dosage guidance, so a transparent calculator is useful.

## Model / method

`CrCl = (140-age)*weight/(72*SCr) * 0.85 (female); dose = normal * CrCl/90`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from renaldose import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\renal-dose-adjuster\renal-dose-adjuster.exe --json result.json
```

## Visuals

- Diagram: `docs/images/renal-dose-adjuster-workflow.svg`
- Demo video: `docs/videos/renal-dose-adjuster-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\renal-dose-adjuster.exe --help
.\renal-dose-adjuster.exe functions
.\renal-dose-adjuster.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
