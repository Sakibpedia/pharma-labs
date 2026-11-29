"""Entry point: build all 20 pharmacological repositories."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_pharma_labs import (  # noqa: E402
    ROOT, AUTHOR, EMAIL, write_repo, pyproject_for, cli_for, readme_for, usecases_for,
)
from specs_01 import SPECS as FIRST  # noqa: E402
from specs_02 import SPECS as SECOND  # noqa: E402

ALL = FIRST + SECOND

for spec in ALL:
    spec["pyproject"] = pyproject_for(spec["name"], spec["package"], spec["description"], spec["deps"])
    spec["cli"] = cli_for(spec["package"], spec["name"])
    spec["readme"] = readme_for(spec)
    spec["usecases"] = usecases_for(spec)
    write_repo(spec)

index = ["# Pharma Labs — 20 analytical tools", "",
         f"Author: {AUTHOR} <{EMAIL}>  ", "Copyright © 2026 S M Nazmuz Sakib. MIT licensed.", "",
         "Research and teaching software only — not a medical device.", "",
         "| # | Repository | Purpose |", "|---|------------|---------|"]
for i, spec in enumerate(ALL, 1):
    index.append(f'| {i} | [{spec["name"]}]({spec["name"]}) | {spec["description"]} |')
index += ["", "## Build Windows executables", "", "```powershell", "python build_exes.py", "```",
          "", "Each repo contains README.md, docs/USE_CASES.md, an SVG workflow diagram",
          "and a short MP4 demo under docs/."]
(ROOT / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")

print(f"Built {len(ALL)} repositories in {ROOT}")
