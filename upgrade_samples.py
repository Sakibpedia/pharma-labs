"""Give every repo a realistic batch sample file."""
from pathlib import Path

from upgrade_apps import REPOS, ROOT

HEADER = "function,times,concentrations,dose,base,cv,n,measured,nominal\n"
ROWS = [
    "analyze,,,,,,,,,\n",
    'nca,"[0,1,2,4]","[0,50,30,10]",100,,,,,\n',
    "monte_carlo,,,,100,0.2,50,,,\n",
    'assay_validation,,,,,,,"[9,19]","[10,20]"\n',
]

for name, _ in REPOS:
    path = ROOT / name / "sample_data.csv"
    path.write_text(HEADER + "".join(ROWS), encoding="utf-8")
    print("sample updated", name)
