# hill-simulator

Explore cooperativity, threshold behaviour and receptor occupancy with Hill curves.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

The Hill coefficient controls how steep a response is. Simulating several slopes makes threshold effects and switch-like behaviour intuitive.

## Model / method

`theta = C^n / (EC50^n + C^n)`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from hillsim import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\hill-simulator\hill-simulator.exe --json result.json
```

## Visuals

- Diagram: `docs/images/hill-simulator-workflow.svg`
- Demo video: `docs/videos/hill-simulator-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\hill-simulator.exe --help
.\hill-simulator.exe functions
.\hill-simulator.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
