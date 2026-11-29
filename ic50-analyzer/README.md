# ic50-analyzer

Fit a four-parameter Hill curve to dose-response data and estimate IC50 or EC50.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

IC50 is only meaningful when the slope and asymptotes are estimated. A fit is more reliable than reading a single crossing point off a plot.

## Model / method

`Y = bottom + (top-bottom) / (1 + (IC50/X)^hill)`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from ic50 import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\ic50-analyzer\ic50-analyzer.exe --json result.json
```

## Visuals

- Diagram: `docs/images/ic50-analyzer-workflow.svg`
- Demo video: `docs/videos/ic50-analyzer-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\ic50-analyzer.exe --help
.\ic50-analyzer.exe functions
.\ic50-analyzer.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
