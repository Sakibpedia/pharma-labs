# formulation-dissolution

Model drug release with Noyes-Whitney and Higuchi approximations.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Dissolution rate can control absorption for poorly soluble drugs. Two simple models cover sink conditions and matrix diffusion.

## Model / method

`Noyes-Whitney: dC/dt = k*(Cs-C); Higuchi: Q = sqrt(D*eps*(2A-eps*Cs)*t)`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from dissolution import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\formulation-dissolution\formulation-dissolution.exe --json result.json
```

## Visuals

- Diagram: `docs/images/formulation-dissolution-workflow.svg`
- Demo video: `docs/videos/formulation-dissolution-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\formulation-dissolution.exe --help
.\formulation-dissolution.exe functions
.\formulation-dissolution.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
