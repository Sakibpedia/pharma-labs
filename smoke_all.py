"""Exercise every command of every application and report failures."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from upgrade_apps import REPOS, ROOT

FAILURES: list[str] = []
CHECKS = 0

for name, package in REPOS:
    repo = ROOT / name
    env = dict(os.environ, PYTHONPATH=str(repo))
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        commands = [
            ["--help"],
            ["--version"],
            ["about"],
            ["functions"],
            ["demo"],
            ["demo", "--json", str(tmp_path / "demo.json")],
            ["config", "--json", str(tmp_path / "job.json")],
            ["run", "--input", str(tmp_path / "job.json")],
            ["batch", "--input", str(repo / "sample_data.csv"),
             "--output", str(tmp_path / "batch.csv")],
            ["report", "--result", str(tmp_path / "demo.json"),
             "--html", str(tmp_path / "report.html")],
            ["examples"],
            ["plot", "--png", str(tmp_path / "chart.png")],
            ["nca", "--times", "0,1,2,4", "--conc", "0,50,30,10", "--dose", "100"],
            ["simulate", "--base", "100", "--cv", "0.2", "--n", "50"],
            ["bootstrap", "--values", "1,2,3,4", "--n", "50"],
            ["scale", "--ref", "10", "--weight-ref", "70", "--weight", "100"],
            ["proportionality", "--doses", "10,20", "--values", "5,10"],
            ["validate", "--measured", "9,19", "--nominal", "10,20"],
        ]
        for command in commands:
            CHECKS += 1
            result = subprocess.run(
                [sys.executable, "-m", package + ".app", *command],
                cwd=repo, env=env, capture_output=True, text=True,
            )
            if result.returncode != 0:
                FAILURES.append(f"{name} :: {' '.join(command)} :: "
                                f"{result.stderr.strip()[:200]}")
        expected = [tmp_path / "demo.json", tmp_path / "batch.csv",
                    tmp_path / "report.html", tmp_path / "chart.png"]
        for path in expected:
            CHECKS += 1
            if not path.exists() or path.stat().st_size == 0:
                FAILURES.append(f"{name} :: missing/empty output {path.name}")

print(f"checks={CHECKS} failures={len(FAILURES)}")
for failure in FAILURES:
    print("FAIL", failure)
