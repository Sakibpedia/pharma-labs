"""Create a browsable HTML gallery linking every tool's docs, diagram and video."""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from specs_01 import SPECS as A  # noqa: E402
from specs_02 import SPECS as B  # noqa: E402

specs = A + B
cards = []
for i, s in enumerate(specs, 1):
    name = s["name"]
    svg = f"{name}/docs/images/{name}-workflow.svg"
    mp4 = f"{name}/docs/videos/{name}-demo.mp4"
    ucs = "".join(
        f"<li><b>{html.escape(u[0])}</b> — {html.escape(u[1])} <i>{html.escape(u[2])}</i></li>"
        for u in s["usecases"]
    )
    cards.append(f"""
<article class="card">
  <h2>{i}. {html.escape(s['title'])}</h2>
  <p>{html.escape(s['description'])}</p>
  <code>{html.escape(s['formula'])}</code>
  <div class="media">
    <img src="{svg}" alt="{html.escape(name)} workflow">
    <video controls preload="none" src="{mp4}"></video>
  </div>
  <details><summary>Full application commands</summary><p><code>demo · functions · run · batch · report · config · examples · plot · interactive · nca · simulate · bootstrap · scale · proportionality · validate · about · version</code><br>See <a href="{name}/docs/CLI_GUIDE.md">CLI guide</a></p></details>
  <details><summary>Four detailed use cases</summary><ol>{ucs}</ol></details>
  <p class="links"><a href="{name}/README.md">README</a> ·
  <a href="{name}/docs/USE_CASES.md">Use cases</a> ·
  <a href="dist/{name}/{name}.exe">Windows exe</a></p>
</article>""")

page = """<!doctype html>
<html><head><meta charset="utf-8"><title>Pharma Labs — 20 Analytical Tools</title>
<style>
body{font-family:system-ui,sans-serif;max-width:1100px;margin:2rem auto;color:#152b3d;background:#f7f9fb}
h1{font-size:2.2rem}.lead{color:#54687c}
.card{background:#fff;border:1px solid #dce5ec;border-radius:12px;padding:1.2rem;margin:1.2rem 0}
.card h2{margin-top:0;font-size:1.25rem}
code{background:#eef3f7;padding:.2rem .4rem;border-radius:4px;display:inline-block}
.media{display:flex;gap:1rem;flex-wrap:wrap;margin:1rem 0}
.media img,.media video{max-width:480px;max-height:260px;border:1px solid #dce5ec;border-radius:8px}
.links a{color:#1f6f78}
details{margin:.8rem 0}
</style></head><body>
<h1>Pharma Labs</h1>
<p class="lead">20 pharmacological analytical tools by S M Nazmuz Sakib ·
sakibpedia@gmail.com · © 2026 · MIT licensed · research and teaching use only.</p>
<p class="lead">Each tool has its own repository, Windows executable, diagram,
demo video and four detailed use cases. None of these tools is a medical device.</p>
""" + "".join(cards) + "\n</body></html>"

out = ROOT / "docs" / "gallery.html"
out.parent.mkdir(exist_ok=True)
out.write_text(page, encoding="utf-8")
print(f"Wrote {out} with {len(cards)} tool cards")
