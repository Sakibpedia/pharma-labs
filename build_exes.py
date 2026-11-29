"""Build a Windows .exe for each of the 20 pharmacological tools.

Usage:  python build_exes.py            (all)
        python build_exes.py pk-onecomp (one repo)
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
BUILD = ROOT / "buildtmp"

REPOS = [
    ("pk-onecomp", "pkone"),
    ("pk-twocomp", "pktwo"),
    ("pk-oral-absorption", "pkoral"),
    ("dose-interval-designer", "doseinterval"),
    ("loading-dose-calc", "loadingdose"),
    ("renal-dose-adjuster", "renaldose"),
    ("hepatic-clearance-model", "hepaticcl"),
    ("protein-binding-calc", "proteinbind"),
    ("ic50-analyzer", "ic50"),
    ("bliss-synergy", "bliss"),
    ("loewe-synergy", "loewe"),
    ("hill-simulator", "hillsim"),
    ("enzyme-inhibition", "enzymekin"),
    ("metabolic-stability", "metstab"),
    ("ddi-interaction-scorer", "ddirisk"),
    ("qt-prolongation-risk", "qtrisk"),
    ("formulation-dissolution", "dissolution"),
    ("solubility-ph-predictor", "solubilityph"),
    ("bioequivalence-stats", "bioequiv"),
    ("tox-risk-assessor", "toxa"),
]


def build_one(name: str, package: str) -> bool:
    repo = ROOT / name
    entry = repo / "run_app.py"
    if not entry.exists():
        entry.write_text(
            "import os, sys\n"
            "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
            f"from {package}.app import main\n"
            "if __name__ == '__main__':\n"
            "    raise SystemExit(main())\n",
            encoding="utf-8",
        )
    target = DIST / name
    target.mkdir(parents=True, exist_ok=True)
    work = BUILD / name
    work.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable, "-m", "PyInstaller", "--onefile", "--clean", "--noconfirm",
        "--distpath", str(target), "--workpath", str(work), "--specpath", str(work),
        "--exclude-module", "matplotlib",
        "--exclude-module", "tkinter",
        "--exclude-module", "IPython",
        "--exclude-module", "pandas",
        "--exclude-module", "sklearn",
        "--name", name, str(entry),
    ]
    print(f"[build] {name}", flush=True)
    result = subprocess.run(cmd, cwd=repo, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stdout[-3000:], result.stderr[-3000:], flush=True)
        return False
    exe = target / f"{name}.exe"
    ok = exe.exists()
    print(f"[{'ok' if ok else 'FAIL'}] {exe} ({exe.stat().st_size if ok else 0} bytes)", flush=True)
    return ok


def main() -> None:
    selected = sys.argv[1:]
    pairs = [p for p in REPOS if not selected or p[0] in selected]
    ok_count = 0
    for name, package in pairs:
        if build_one(name, package):
            ok_count += 1
    print(f"Built {ok_count}/{len(pairs)} executables", flush=True)


if __name__ == "__main__":
    main()
