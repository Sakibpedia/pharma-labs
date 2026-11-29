# pk-twocomp

Model central and peripheral compartments with distribution and elimination rates.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

Many drugs show a fast distribution phase followed by a slower elimination phase. A two-compartment model captures the biphasic decline that a one-compartment model misses.

## Model / method

`dA1/dt = -(k12+k10)A1 + k21A2 ; dA2/dt = k12A1 - k21A2`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from pktwo import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\pk-twocomp\pk-twocomp.exe --json result.json
```

## Visuals

- Diagram: `docs/images/pk-twocomp-workflow.svg`
- Demo video: `docs/videos/pk-twocomp-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\pk-twocomp.exe --help
.\pk-twocomp.exe functions
.\pk-twocomp.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
