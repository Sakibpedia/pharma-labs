# bioequivalence-stats

Evaluate 80-125% bioequivalence criteria from log-transformed ratio data.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Bioequivalence decisions depend on confidence intervals around the test/reference ratio, not on a single point estimate.

## Model / method

`90% CI for geometric mean ratio; acceptance 80.00%-125.00%`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from bioequiv import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\bioequivalence-stats\bioequivalence-stats.exe --json result.json
```

## Visuals

- Diagram: `docs/images/bioequivalence-stats-workflow.svg`
- Demo video: `docs/videos/bioequivalence-stats-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\bioequivalence-stats.exe --help
.\bioequivalence-stats.exe functions
.\bioequivalence-stats.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
