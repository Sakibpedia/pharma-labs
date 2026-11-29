# tox-risk-assessor

Derive an acceptable daily intake and margin of safety from toxicity study data.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Risk assessment converts a NOAEL into a health-based guidance value using uncertainty factors, then compares it with estimated exposure.

## Model / method

`ADI = NOAEL / UF ; MoS = NOAEL / exposure ; risk = exposure / ADI`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from toxa import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\tox-risk-assessor\tox-risk-assessor.exe --json result.json
```

## Visuals

- Diagram: `docs/images/tox-risk-assessor-workflow.svg`
- Demo video: `docs/videos/tox-risk-assessor-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\tox-risk-assessor.exe --help
.\tox-risk-assessor.exe functions
.\tox-risk-assessor.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
