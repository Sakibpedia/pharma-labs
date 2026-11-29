# hepatic-clearance-model

Estimate hepatic extraction and clearance from blood flow, free fraction and intrinsic clearance.

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## Why this tool exists

The well-stirred model explains why low-extraction drugs respond to enzyme changes while high-extraction drugs respond to liver blood flow.

## Model / method

`CLh = Qh * fu * CLint / (Qh + fu * CLint); ER = CLh / Qh`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from hepaticcl import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\dist\hepatic-clearance-model\hepatic-clearance-model.exe --json result.json
```

## Visuals

- Diagram: `docs/images/hepatic-clearance-model-workflow.svg`
- Demo video: `docs/videos/hepatic-clearance-model-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Full application

Complete CLI application with eight commands (`demo`, `functions`, `run`, `batch`, `report`, `config`, `about`, `version`), CSV batch processing, JSON job files, HTML reporting and optional logging. See [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).

```powershell
.\hepatic-clearance-model.exe --help
.\hepatic-clearance-model.exe functions
.\hepatic-clearance-model.exe demo --json result.json
```

## Tests

```bash
python -m pytest -q
```
