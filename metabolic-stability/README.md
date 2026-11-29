# metabolic-stability

Estimate in vitro half-life, intrinsic clearance and hepatic scaling.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Metabolic stability screens are usually run in microsomes or hepatocytes. Scaling them to whole-liver clearance helps rank compounds before animal studies.

## Model / method

`CLint = 0.693 / t1/2 * (incubation volume / protein amount)`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from metstab import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\metabolic-stability\metabolic-stability.exe --json result.json
```

## Visuals

- Diagram: `docs/images/metabolic-stability-workflow.svg`
- Demo video: `docs/videos/metabolic-stability-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\metabolic-stability.exe --help
.\metabolic-stability.exe functions
.\metabolic-stability.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
