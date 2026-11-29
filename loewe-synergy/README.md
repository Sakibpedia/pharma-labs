# loewe-synergy

Compute a combination index using the Loewe additivity reference model.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Loewe additivity assumes a drug does not interact with itself. A combination index below one indicates synergy under this reference, independently of Bliss independence.

## Model / method

`CI = d1/D1 + d2/D2 (at a fixed effect level)`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from loewe import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\loewe-synergy\loewe-synergy.exe --json result.json
```

## Visuals

- Diagram: `docs/images/loewe-synergy-workflow.svg`
- Demo video: `docs/videos/loewe-synergy-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\loewe-synergy.exe --help
.\loewe-synergy.exe functions
.\loewe-synergy.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
