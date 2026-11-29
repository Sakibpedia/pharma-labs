# dose-interval-designer

Choose a dosing interval that keeps concentrations inside a target window.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Dosing too rarely drops below the minimum effective concentration; dosing too often risks toxicity. This tool derives an interval from the window and elimination rate.

## Model / method

`tau = ln(Cmax_target / Cmin_target) / ke`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from doseinterval import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\dose-interval-designer\dose-interval-designer.exe --json result.json
```

## Visuals

- Diagram: `docs/images/dose-interval-designer-workflow.svg`
- Demo video: `docs/videos/dose-interval-designer-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\dose-interval-designer.exe --help
.\dose-interval-designer.exe functions
.\dose-interval-designer.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
