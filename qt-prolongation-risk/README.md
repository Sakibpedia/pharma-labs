# qt-prolongation-risk

Estimate a safety margin from hERG potency and unbound plasma concentration.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Blockade of the hERG channel is associated with QT prolongation. A concentration-to-IC50 margin is a common early safety triage metric.

## Model / method

`margin = hERG IC50 / unbound Cmax ; margin < 30 is a flag`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from qtrisk import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\qt-prolongation-risk\qt-prolongation-risk.exe --json result.json
```

## Visuals

- Diagram: `docs/images/qt-prolongation-risk-workflow.svg`
- Demo video: `docs/videos/qt-prolongation-risk-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\qt-prolongation-risk.exe --help
.\qt-prolongation-risk.exe functions
.\qt-prolongation-risk.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
