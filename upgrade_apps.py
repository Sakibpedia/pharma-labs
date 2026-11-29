"""Upgrade all 20 repos into full command-line applications."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
AUTHOR = "S M Nazmuz Sakib"
EMAIL = "sakibpedia@gmail.com"

REPOS = [
    ("pk-onecomp", "pkone"), ("pk-twocomp", "pktwo"),
    ("pk-oral-absorption", "pkoral"), ("dose-interval-designer", "doseinterval"),
    ("loading-dose-calc", "loadingdose"), ("renal-dose-adjuster", "renaldose"),
    ("hepatic-clearance-model", "hepaticcl"), ("protein-binding-calc", "proteinbind"),
    ("ic50-analyzer", "ic50"), ("bliss-synergy", "bliss"),
    ("loewe-synergy", "loewe"), ("hill-simulator", "hillsim"),
    ("enzyme-inhibition", "enzymekin"), ("metabolic-stability", "metstab"),
    ("ddi-interaction-scorer", "ddirisk"), ("qt-prolongation-risk", "qtrisk"),
    ("formulation-dissolution", "dissolution"),
    ("solubility-ph-predictor", "solubilityph"),
    ("bioequivalence-stats", "bioequiv"), ("tox-risk-assessor", "toxa"),
]

APP = r'''"""Full command-line application for __NAME__.

Commands: demo, functions, run, batch, report, config, about, version.
Results are JSON-serialisable and can be exported to CSV or HTML.
"""

from __future__ import annotations

import argparse
import csv
import inspect
import json
import logging
import sys
from pathlib import Path

from . import __version__, core

AUTHOR = "__AUTHOR__"
EMAIL = "__EMAIL__"
TOOL = "__NAME__"
LOGGER = logging.getLogger(TOOL)


def _functions():
    return {n: obj for n, obj in vars(core).items()
            if inspect.isfunction(obj) and not n.startswith("_")
            and obj.__module__ == core.__name__}


def _coerce(text):
    if text is None:
        return None
    try:
        return json.loads(text)
    except (ValueError, TypeError):
        return text


def call_function(name, supplied=None):
    supplied = dict(supplied or {})
    registry = _functions()
    if name not in registry:
        raise ValueError("unknown function: %s. Use 'functions' to list them." % name)
    fn = registry[name]
    signature = inspect.signature(fn)
    kwargs = {}
    for parameter in signature.parameters.values():
        if parameter.name in supplied:
            kwargs[parameter.name] = _coerce(supplied[parameter.name])
        elif parameter.default is inspect.Parameter.empty:
            raise ValueError("missing required argument: %s" % parameter.name)
    LOGGER.info("calling %s with %s", name, kwargs)
    return fn(**kwargs)


def _write_json(data, path=None):
    text = json.dumps(data, indent=2, default=str)
    if path:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        LOGGER.info("wrote %s", path)
    else:
        print(text)


def _read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def cmd_demo(args):
    _write_json(core.analyze(), args.json)


def cmd_functions(args):
    lines = []
    for name, fn in sorted(_functions().items()):
        doc = (fn.__doc__ or "").strip().splitlines()
        lines.append({"function": name, "signature": str(inspect.signature(fn)),
                      "description": doc[0] if doc else ""})
    _write_json(lines, args.json)


def cmd_run(args):
    function = args.function or "analyze"
    values = {}
    for item in args.arg or []:
        if "=" not in item:
            raise ValueError("expected NAME=VALUE, got %s" % item)
        key, value = item.split("=", 1)
        values[key] = value
    if args.input:
        payload = _read_json(args.input)
        function = payload.get("function", function)
        values.update(payload.get("args", {}))
    _write_json(call_function(function, values), args.json)


def cmd_batch(args):
    rows = []
    with open(args.input, newline="", encoding="utf-8") as handle:
        for index, row in enumerate(csv.DictReader(handle), 1):
            values = {k: v for k, v in row.items()
                      if k != "function" and v not in (None, "")}
            function = row.get("function") or args.function
            try:
                result = call_function(function, values)
                rows.append({"row": index, "function": function,
                             "status": "ok", "result": result})
            except Exception as exc:
                rows.append({"row": index, "function": function,
                             "status": "error", "error": str(exc)})
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["row", "function", "status", "result"])
        for item in rows:
            payload = item.get("result", item.get("error"))
            writer.writerow([item["row"], item["function"], item["status"],
                             json.dumps(payload, default=str)])
    print("Processed %d rows -> %s" % (len(rows), target))


def cmd_report(args):
    payload = _read_json(args.result) if args.result else core.analyze()
    if isinstance(payload, list):
        body = "".join("<li>%s</li>" % str(item) for item in payload)
    elif isinstance(payload, dict):
        body = "".join("<h3>%s</h3><pre>%s</pre>" % (
            key, json.dumps(value, indent=2, default=str))
            for key, value in payload.items())
    else:
        body = "<pre>%s</pre>" % payload
    page = ("<!doctype html><html><head><meta charset='utf-8'>"
            "<title>" + TOOL + " report</title><style>"
            "body{font-family:system-ui,sans-serif;max-width:900px;margin:2rem auto;color:#152b3d}"
            "pre{background:#eef3f7;padding:1rem;border-radius:8px;white-space:pre-wrap}"
            "</style></head><body><h1>" + TOOL + " report</h1>" + body +
            "<p><em>" + AUTHOR + " &lt;" + EMAIL + "&gt; · research use only</em></p>"
            "</body></html>")
    target = Path(args.html)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")
    print("Wrote %s" % args.html)


def cmd_config(args):
    _write_json({"function": "analyze", "args": {}}, args.json)


def cmd_examples(args):
    examples = [
        {"description": "Built-in demonstration", "command": "demo"},
        {"description": "Run the analysis from a JSON job file",
         "command": "run --input job.json"},
        {"description": "Process a CSV file in batch",
         "command": "batch --input sample_data.csv --output results.csv"},
        {"description": "Render an HTML report",
         "command": "report --result result.json --html report.html"},
    ]
    for name, fn in sorted(_functions().items()):
        if name == "analyze":
            continue
        signature = inspect.signature(fn)
        arguments = []
        for parameter in signature.parameters.values():
            hint = "1"
            if parameter.annotation is int:
                hint = "1"
            elif parameter.annotation is float:
                hint = "1.0"
            arguments.append(parameter.name + "=" + hint)
        examples.append({"description": "Call " + name,
                         "command": "run --function " + name +
                                    (" --arg " + " --arg ".join(arguments) if arguments else "")})
    _write_json(examples, args.json)


def _numeric_series(data):
    if isinstance(data, dict):
        preferred = ("curve", "concentration", "occupancy", "fraction_released",
                     "remaining_pct", "solubility_mg_mL", "amounts_central",
                     "amounts_peripheral", "pH", "values")
        for key in preferred:
            value = data.get(key)
            if isinstance(value, list) and value and all(
                    isinstance(item, (int, float)) for item in value):
                return key, [float(item) for item in value]
        for value in data.values():
            found = _numeric_series(value)
            if found:
                return found
    elif isinstance(data, list) and data and all(
            isinstance(item, (int, float)) for item in data):
        return "values", [float(item) for item in data]
    return None


def _numeric_scalars(data):
    values = []
    if isinstance(data, dict):
        for value in data.values():
            values.extend(_numeric_scalars(value))
    elif isinstance(data, (int, float)) and not isinstance(data, bool):
        values.append(float(data))
    return values


def cmd_plot(args):
    payload = _read_json(args.result) if args.result else core.analyze()
    found = _numeric_series(payload)
    if found:
        label, values = found
    else:
        values = _numeric_scalars(payload)
        label = "numeric outputs"
    if not values:
        raise ValueError("no numeric series found to plot")
    target = Path(args.png)
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        figure, axis = plt.subplots(figsize=(8, 4.5))
        axis.plot(values, marker="o", linewidth=2)
        axis.set_title(TOOL + " — " + label)
        axis.set_xlabel("index")
        axis.set_ylabel(str(label))
        axis.grid(alpha=0.3)
        figure.tight_layout()
        figure.savefig(target, dpi=120)
        plt.close(figure)
        print("Wrote %s" % target)
    except Exception:
        width, height = 800, 420
        lo, hi = min(values), max(values)
        span = max(1e-9, hi - lo)
        points = []
        for index, value in enumerate(values):
            x = 60 + index * (width - 100) / max(1, len(values) - 1)
            y = height - 60 - (value - lo) / span * (height - 120)
            points.append("%.1f,%.1f" % (x, y))
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">'
               '<rect width="100%%" height="100%%" fill="white"/>'
               '<text x="60" y="40" font-size="20">%s - %s</text>'
               '<polyline fill="none" stroke="#1f6f78" stroke-width="2" points="%s"/>'
               '</svg>') % (width, height, TOOL, label, " ".join(points))
        fallback = target.with_suffix(".svg")
        fallback.write_text(svg, encoding="utf-8")
        print("Wrote %s (SVG fallback)" % fallback)


def cmd_interactive(args):
    print(TOOL + " interactive mode. Type 'help', 'quit', or function arguments.")
    while True:
        try:
            line = input("> ").strip()
        except EOFError:
            break
        if not line:
            continue
        if line.lower() in ("quit", "exit"):
            break
        if line.lower() == "help":
            print("Functions: " + ", ".join(sorted(_functions())))
            continue
        parts = line.split()
        values = {}
        for item in parts[1:]:
            if "=" in item:
                key, value = item.split("=", 1)
                values[key] = value
        try:
            print(json.dumps(call_function(parts[0], values), default=str))
        except Exception as exc:
            print("error: %s" % exc)


def cmd_about(args):
    print(TOOL + " — pharmacological analytical application")
    print("Author: " + AUTHOR + " <" + EMAIL + ">")
    print("Copyright (c) 2026 S M Nazmuz Sakib. MIT licensed.")
    print("Research and teaching software only; not a medical device.")


def cmd_version(args):
    print(TOOL + " " + __version__)


def build_parser():
    parser = argparse.ArgumentParser(
        prog=TOOL, description="Full application: " + TOOL)
    parser.add_argument("--version", action="version", version="%(prog)s " + __version__)
    parser.add_argument("--log", help="Write a timestamped log file")
    parser.add_argument("--quiet", action="store_true", help="Suppress console logging")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("demo", help="Run the built-in demonstration")
    p.add_argument("--json", help="Write JSON result to this file")
    p.set_defaults(func=cmd_demo)

    p = sub.add_parser("functions", help="List callable functions with signatures")
    p.add_argument("--json", help="Write JSON result to this file")
    p.set_defaults(func=cmd_functions)

    p = sub.add_parser("run", help="Call a function with NAME=VALUE arguments")
    p.add_argument("--function", help="Function name (default: analyze)")
    p.add_argument("--arg", action="append", help="Argument NAME=VALUE (repeatable)")
    p.add_argument("--input", help="JSON job file with function and args")
    p.add_argument("--json", help="Write JSON result to this file")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("batch", help="Process a CSV file row by row")
    p.add_argument("--input", required=True, help="CSV with optional 'function' column")
    p.add_argument("--function", default="analyze", help="Fallback function name")
    p.add_argument("--output", required=True, help="CSV output file")
    p.set_defaults(func=cmd_batch)

    p = sub.add_parser("report", help="Render a JSON result as standalone HTML")
    p.add_argument("--result", help="JSON result file (default: demo result)")
    p.add_argument("--html", required=True, help="HTML output file")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("config", help="Write a JSON job template")
    p.add_argument("--json", required=True, help="Template output file")
    p.set_defaults(func=cmd_config)

    p = sub.add_parser("examples", help="List worked command examples")
    p.add_argument("--json", help="Write examples to this file")
    p.set_defaults(func=cmd_examples)

    p = sub.add_parser("plot", help="Plot a numeric series to PNG")
    p.add_argument("--result", help="JSON result file (default: demo result)")
    p.add_argument("--png", required=True, help="PNG output file")
    p.set_defaults(func=cmd_plot)

    sub.add_parser("interactive", help="Start an interactive function shell").set_defaults(
        func=cmd_interactive)

    sub.add_parser("about", help="Author, licence and scope").set_defaults(func=cmd_about)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.WARNING if args.quiet else logging.INFO,
        filename=args.log,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    if not getattr(args, "func", None):
        parser.print_help()
        return 0
    try:
        args.func(args)
    except Exception as exc:
        LOGGER.exception("command failed")
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''


def main():
    for name, package in REPOS:
        repo = ROOT / name
        if not repo.exists():
            print("missing", name)
            continue
        source = (APP.replace("__NAME__", name)
                     .replace("__AUTHOR__", AUTHOR)
                     .replace("__EMAIL__", EMAIL))
        (repo / package / "app.py").write_text(source, encoding="utf-8")
        (repo / "run_app.py").write_text(
            "import os, sys\n"
            "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
            "from " + package + ".app import main\n"
            "if __name__ == '__main__':\n"
            "    raise SystemExit(main())\n",
            encoding="utf-8",
        )
        (repo / "sample_data.csv").write_text(
            "function\nanalyze\nanalyze\n", encoding="utf-8"
        )
        (repo / "docs" / "CLI_GUIDE.md").write_text(
            "# Command line guide — " + name + "\n\n"
            "The exe and the Python module expose the same commands.\n\n"
            "```powershell\n.\\dist\\" + name + "\\" + name + ".exe --help\n"
            "python -m " + package + ".app --help\n```\n\n"
            "## Commands\n\n"
            "| Command | Purpose |\n|---|---|\n"
            "| `demo` | Built-in demonstration as JSON |\n"
            "| `functions` | List callable functions and signatures |\n"
            "| `run --function NAME --arg K=V` | Call any function |\n"
            "| `run --input job.json` | Read function and args from JSON |\n"
            "| `batch --input rows.csv --output out.csv` | CSV batch processing |\n"
            "| `report --result out.json --html report.html` | HTML report |\n"
            "| `config --json template.json` | Input template |\n"
            "| `examples` | Worked command examples for every function |\n"
            "| `plot --result out.json --png chart.png` | Plot a numeric series |\n"
            "| `interactive` | Function shell for repeated calls |\n"
            "| `about`, `version` | Provenance and version |\n\n"
            "Use `--log run.log` for a log file and `--quiet` to silence console logging.\n\n"
            "© 2026 " + AUTHOR + " <" + EMAIL + "> — research use only.\n",
            encoding="utf-8",
        )
        readme = repo / "README.md"
        text = readme.read_text(encoding="utf-8")
        if "## Full application" not in text:
            extra = (
                "## Full application\n\n"
                "Complete CLI application with eleven commands (`demo`, `functions`, `run`, "
                "`batch`, `report`, `config`, `examples`, `plot`, `interactive`, `about`, "
                "`version`), CSV batch processing, JSON "
                "job files, HTML reporting and optional logging. See "
                "[docs/CLI_GUIDE.md](docs/CLI_GUIDE.md).\n\n"
                "```powershell\n.\\" + name + ".exe --help\n"
                ".\\" + name + ".exe functions\n"
                ".\\" + name + ".exe demo --json result.json\n```\n\n"
            )
            text = text.replace("## Tests", extra + "## Tests")
            readme.write_text(text, encoding="utf-8")
        pyproject = repo / "pyproject.toml"
        content = pyproject.read_text(encoding="utf-8")
        content = content.replace(name + ' = "' + package + '.cli:main"',
                                  name + ' = "' + package + '.app:main"')
        if "matplotlib" not in content:
            content = content.replace("dependencies = [", "dependencies = ['matplotlib', ", 1)
        pyproject.write_text(content, encoding="utf-8")
        print("upgraded", name)


if __name__ == "__main__":
    main()
