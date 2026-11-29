"""Build 20 distinct pharmacological analysis repositories on D:\\pharma-labs.

Each repo: pyproject, README, detailed use cases, MIT licence with copyright,
package, CLI, tests, an SVG diagram and a short MP4 demo. A Windows .exe is
built for each repo with PyInstaller by build_exes.py.
"""

from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AUTHOR = "S M Nazmuz Sakib"
EMAIL = "sakibpedia@gmail.com"

LICENSE = f"""MIT License

Copyright (c) 2026 {AUTHOR} <{EMAIL}>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

GITIGNORE = "__pycache__/\n*.py[cod]\n.pytest_cache/\n*.egg-info/\nbuild/\ndist/\n.venv/\n"


def make_svg(title: str, formula: str, steps: list[str], colour: str = "#1f6f78") -> str:
    rows = "".join(
        f'<text x="60" y="{230 + i * 46}" font-size="19" fill="#243447">{i+1}. {s}</text>'
        for i, s in enumerate(steps)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{270 + len(steps)*46}" viewBox="0 0 900 {270 + len(steps)*46}">
<rect width="900" height="{270 + len(steps)*46}" fill="#ffffff"/>
<rect width="900" height="12" fill="{colour}"/>
<text x="60" y="80" font-size="34" font-weight="bold" fill="#152b3d">{title}</text>
<text x="60" y="135" font-size="22" font-family="monospace" fill="{colour}">{formula}</text>
<line x1="60" y1="165" x2="840" y2="165" stroke="#d7e0e8" stroke-width="2"/>
{rows}
<text x="60" y="{250 + len(steps)*46}" font-size="15" fill="#6b7c8c">{AUTHOR} · {EMAIL} · research/teaching use only</text>
</svg>'''


def make_video(path: Path, title: str, values: list[float], colour=(32, 140, 150)) -> None:
    """Render a tiny animated line-chart MP4 using OpenCV only."""
    import cv2
    import numpy as np

    w, h = 640, 360
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), 8, (w, h))
    if not writer.isOpened():
        return
    series = np.asarray(values, dtype=float)
    lo, hi = float(np.nanmin(series)), float(np.nanmax(series))
    span = max(1e-9, hi - lo)
    frames = 24
    for frame in range(frames):
        canvas = np.full((h, w, 3), 250, dtype=np.uint8)
        cv2.rectangle(canvas, (40, 40), (w - 20, h - 40), (235, 241, 247), -1)
        cv2.putText(canvas, title, (48, 72), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (30, 45, 60), 1, cv2.LINE_AA)
        count = max(2, int(len(series) * (frame + 1) / frames))
        xs = np.linspace(50, w - 35, count)
        ys = [h - 60 - int((v - lo) / span * (h - 100)) for v in series[:count]]
        for i in range(1, len(xs)):
            cv2.line(canvas, (int(xs[i-1]), ys[i-1]), (int(xs[i]), ys[i]), colour, 2, cv2.LINE_AA)
        cv2.putText(canvas, f"frame {frame+1}/{frames}", (48, h - 18),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, (110, 125, 140), 1, cv2.LINE_AA)
        writer.write(canvas)
    writer.release()


def write_repo(spec: dict) -> None:
    name = spec["name"]
    package = spec["package"]
    root = ROOT / name
    root.mkdir(parents=True, exist_ok=True)
    for sub in ("tests", "docs/images", "docs/videos"):
        (root / sub).mkdir(parents=True, exist_ok=True)

    (root / "README.md").write_text(spec["readme"], encoding="utf-8")
    (root / "docs/USE_CASES.md").write_text(spec["usecases"], encoding="utf-8")
    (root / "pyproject.toml").write_text(spec["pyproject"], encoding="utf-8")
    (root / "LICENSE").write_text(LICENSE, encoding="utf-8")
    (root / ".gitignore").write_text(GITIGNORE, encoding="utf-8")

    pkg = root / package
    pkg.mkdir(exist_ok=True)
    (pkg / "__init__.py").write_text(
        f'"""{spec["description"]}"""\n\n__version__ = "1.0.0"\n\nfrom .core import analyze  # noqa: F401\n',
        encoding="utf-8",
    )
    (pkg / "core.py").write_text(spec["core"], encoding="utf-8")
    (pkg / "cli.py").write_text(spec["cli"], encoding="utf-8")
    (root / "tests/test_core.py").write_text(spec["tests"], encoding="utf-8")

    (root / f"docs/images/{name}-workflow.svg").write_text(
        make_svg(spec["title"], spec["formula"], spec["steps"]), encoding="utf-8"
    )
    make_video(root / f"docs/videos/{name}-demo.mp4", spec["title"], spec["preview"])


def cli_for(package: str, name: str) -> str:
    return f'''"""Windows/Linux CLI for {name}."""

from __future__ import annotations

import argparse
import json

from .core import analyze


def main() -> None:
    parser = argparse.ArgumentParser(description="{name} — {AUTHOR}")
    parser.add_argument("--json", dest="json_path", help="Write JSON output to this path")
    parser.add_argument("--demo", action="store_true", help="Run the built-in demonstration")
    args = parser.parse_args()
    result = analyze()
    text = json.dumps(result, indent=2, default=str)
    if args.json_path:
        with open(args.json_path, "w", encoding="utf-8") as handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
'''


def pyproject_for(name: str, package: str, description: str, deps: str) -> str:
    command = name
    return f'''[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "{name}"
version = "1.0.0"
description = "{description}"
readme = "README.md"
requires-python = ">=3.10"
authors = [{{name = "{AUTHOR}", email = "{EMAIL}"}}]
license = {{text = "MIT"}}
dependencies = [{deps}]

[project.scripts]
{command} = "{package}.cli:main"

[tool.setuptools.packages.find]
where = ["."]
include = ["{package}*"]
'''


def readme_for(spec: dict) -> str:
    return f'''# {spec["name"]}

{spec["description"]}

**Author:** {AUTHOR} <{EMAIL}>  
**Copyright:** © 2026 {AUTHOR}. MIT licensed.

## Why this tool exists

{spec["why"]}

## Model / method

`{spec["formula"]}`

## Detailed use cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for four worked scenarios with
inputs, interpretation, and caveats.

## Quick start (Python)

```python
from {spec["package"]} import analyze
print(analyze())
```

## Quick start (Windows exe)

```powershell
.\\dist\\{spec["name"]}\\{spec["name"]}.exe --json result.json
```

## Visuals

- Diagram: `docs/images/{spec["name"]}-workflow.svg`
- Demo video: `docs/videos/{spec["name"]}-demo.mp4`

## Safety and scope

Research and teaching software only. It is **not** a medical device and must
not be used to make patient-specific dosing or treatment decisions. All outputs
require review by a qualified professional.

## Tests

```bash
python -m pytest -q
```
'''


def usecases_for(spec: dict) -> str:
    bullets = "\n\n".join(
        f"### {i+1}. {uc[0]}\n\nContext: {uc[1]}\n\nInterpretation: {uc[2]}"
        for i, uc in enumerate(spec["usecases"])
    )
    return f'''# Use cases — {spec["name"]}

{spec["description"]}

{bullets}

## Reporting note

All results are descriptive model outputs. Attach the input values, units and
assumptions to any report. © 2026 {AUTHOR} <{EMAIL}>.
'''
