# protein-binding-calc

Compute free fraction and its effect on apparent volume of distribution.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Only unbound drug crosses membranes and interacts with targets. Small changes in binding can shift free concentration and apparent Vd.

## Model / method

`fu = 1/(1 + Ka*P); Vd = Vp + (fu/fu_t) * Vt`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from proteinbind import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\protein-binding-calc\protein-binding-calc.exe --json result.json
```

## Visuals

- Diagram: `docs/images/protein-binding-calc-workflow.svg`
- Demo video: `docs/videos/protein-binding-calc-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\protein-binding-calc.exe --help
.\protein-binding-calc.exe functions
.\protein-binding-calc.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
