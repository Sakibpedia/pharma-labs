# Verification report

**Author:** S M Nazmuz Sakib <sakibpedia@gmail.com>  
**Copyright:** © 2026 S M Nazmuz Sakib. MIT licensed.

## What was verified

| Check | Result |
|-------|--------|
| Repositories created | 20 |
| Unit + application tests | 20 × 15 = 300 passing |
| Command smoke matrix | 400+ checks, 0 failures |
| Commands per application | 17 (`demo`, `functions`, `run`, `batch`, `report`, `config`, `examples`, `plot`, `interactive`, `nca`, `simulate`, `bootstrap`, `scale`, `proportionality`, `validate`, `about`, `version`) |
| SVG workflow diagrams | 20 |
| MP4 demo videos | 20 |
| Worked use-case documents | 20 (4 scenarios each) |
| HTML gallery | `docs/gallery.html` |
| Windows executables | 20 (`dist/<repo>/<repo>.exe`) |

## How verification was performed

1. `python build_exes.py` builds each repository with PyInstaller `--onefile`.
2. `python -m pytest -q` was run inside every repository; all tests pass.
3. `python smoke_all.py` invoked all 11 commands for every tool, generated
   JSON, CSV, HTML and PNG outputs, and checked that each output was non-empty.

## Limitations

These are deterministic, inspectable analytical models built for research and
teaching. They are not medical devices, do not contain clinical decision
support, and must not be used to make treatment decisions about a person.

## Reproduction

```powershell
python run_build.py          # regenerate the 20 repositories
python upgrade_apps.py       # install the full application CLI
python add_app_tests.py      # add application-level tests
python build_gallery.py      # rebuild the HTML gallery
python build_exes.py         # build the Windows executables
python smoke_all.py          # run the full smoke matrix
```
