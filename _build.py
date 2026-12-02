import markdown
import os

SRC = "/Users/manks/Desktop/GHG Dashboard Practice Project/deliverables"
OUT = "/tmp/ghg_deploy"

FILES = [
    ("week2_data_quality_audit.md", "week2_data_quality_audit.html", "Week 2 — Data Quality Audit"),
    ("week4_materiality_and_roadmap.md", "week4_materiality_and_roadmap.html", "Week 4 — Materiality & Roadmap"),
    ("week6_disclosure_narrative.md", "week6_disclosure_narrative.html", "Week 6 — Disclosure Narrative"),
]

CSS = """
:root {
  --bg: #1e1a1e; --bg-light: #252025; --border: #2e2a2e;
  --text: #f2ece8; --text-mid: #a09898; --text-dim: #6b6468; --accent: #b87355;
}
* { box-sizing: border-box; }
body {
  margin: 0; background: var(--bg); color: var(--text-mid);
  font-family: 'Jost', -apple-system, sans-serif; font-weight: 300;
  line-height: 1.85; font-size: clamp(15px, 1.4vw, 16.5px);
}
.wrapper { max-width: 860px; margin: 0 auto; padding: 4rem clamp(1.5rem, 5vw, 4rem) 6rem; }
.topnav {
  position: sticky; top: 0; z-index: 5; background: rgba(30,26,30,0.9);
  backdrop-filter: blur(10px); border-bottom: 1px solid var(--border);
  padding: 1rem clamp(1.5rem, 5vw, 4rem); display: flex; gap: 1.5rem; flex-wrap: wrap;
  font-size: 0.78rem; letter-spacing: 0.04em; text-transform: uppercase;
}
.topnav a { color: var(--text-dim); text-decoration: none; }
.topnav a:hover, .topnav a.current { color: var(--accent); }
h1 { color: var(--text); font-weight: 400; font-size: clamp(1.5rem, 3vw, 2rem); margin: 0 0 0.3rem; line-height: 1.3; }
h2 { color: var(--text); font-weight: 400; font-size: 1.25rem; margin: 2.6rem 0 1rem; padding-top: 0.8rem; border-top: 1px solid var(--border); }
h2:first-of-type { border-top: none; padding-top: 0; }
h3 { color: var(--accent); font-weight: 400; font-size: 1.02rem; margin: 1.8rem 0 0.7rem; }
p { margin: 0.8rem 0; }
a { color: var(--accent); }
strong { color: var(--text); font-weight: 500; }
hr { border: none; border-top: 1px solid var(--border); margin: 2rem 0; }
blockquote { margin: 1rem 0; padding: 0.8rem 1.2rem; background: var(--bg-light); border-left: 3px solid var(--accent); border-radius: 0 6px 6px 0; font-size: 0.92rem; }
table { width: 100%; border-collapse: collapse; margin: 1.3rem 0; font-size: 0.85rem; background: var(--bg-light); border: 1px solid var(--border); border-radius: 6px; overflow: hidden; }
th, td { text-align: left; padding: 0.6rem 0.75rem; border-bottom: 1px solid var(--border); vertical-align: top; }
th { background: rgba(184,115,85,0.12); color: var(--accent); font-weight: 500; text-transform: uppercase; font-size: 0.7rem; letter-spacing: 0.05em; }
tr:last-child td { border-bottom: none; }
ul, ol { padding-left: 1.3rem; }
li { margin: 0.35rem 0; }
code { background: var(--bg-light); padding: 0.1rem 0.4rem; border-radius: 4px; font-size: 0.88em; color: var(--text); }
.meta { color: var(--text-dim); font-size: 0.85rem; margin-bottom: 2rem; }
footer { max-width: 860px; margin: 0 auto; padding: 0 clamp(1.5rem, 5vw, 4rem) 3rem; color: var(--text-dim); font-size: 0.78rem; }
"""

NAV_ITEMS = [
    ("index.html", "Index"),
    ("week2_data_quality_audit.html", "Week 2"),
    ("week3_carbon_inventory.html", "Week 3"),
    ("week4_materiality_and_roadmap.html", "Week 4"),
    ("week5_tracking_dashboard.html", "Week 5"),
    ("week6_disclosure_narrative.html", "Week 6"),
]

def build_nav(current):
    parts = []
    for href, label in NAV_ITEMS:
        cls = "current" if href == current else ""
        parts.append(f'<a href="{href}" class="{cls}">{label}</a>')
    return "\n".join(parts)

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<div class="topnav">{nav}</div>
<div class="wrapper">
{body}
</div>
<footer>Southern Provisions Distribution Co. and four other simulated clients &middot; 6-week sustainability consulting practice project &middot; not real client data</footer>
</body>
</html>
"""

md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])

for src, href, title in FILES:
    with open(os.path.join(SRC, src), "r", encoding="utf-8") as f:
        text = f.read()
    md.reset()
    body = md.convert(text)
    page = PAGE.format(title=title, css=CSS, nav=build_nav(href), body=body)
    with open(os.path.join(OUT, href), "w", encoding="utf-8") as f:
        f.write(page)
    print("wrote", href)

# Patch nav into the existing week3/week5 HTML files (they have their own full <html> docs already)
for href in ["week3_carbon_inventory.html", "week5_tracking_dashboard.html"]:
    path = os.path.join(OUT, href)
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()
    nav_html = f'<div class="topnav" style="position:sticky;top:0;z-index:999;background:rgba(30,26,30,0.95);backdrop-filter:blur(10px);border-bottom:1px solid #2e2a2e;padding:1rem clamp(1.5rem,5vw,4rem);display:flex;gap:1.5rem;flex-wrap:wrap;font-size:0.78rem;letter-spacing:0.04em;text-transform:uppercase;font-family:sans-serif;">{build_nav(href)}</div>'
    nav_css_fix = '<style>.topnav a{color:#6b6468 !important;text-decoration:none;}.topnav a:hover,.topnav a.current{color:#b87355 !important;}</style>'
    if "<body>" in html:
        html = html.replace("<body>", "<body>" + nav_css_fix + nav_html, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("patched nav into", href)

# Index page
index_items = "\n".join(f'<li><a href="{href}">{title}</a></li>' for href, title in [
    ("week2_data_quality_audit.html", "Week 2 — Data Quality Audit"),
    ("week3_carbon_inventory.html", "Week 3 — Carbon Inventory (Interactive Dashboard)"),
    ("week4_materiality_and_roadmap.html", "Week 4 — Materiality & Reduction Roadmap"),
    ("week5_tracking_dashboard.html", "Week 5 — Progress Tracking Dashboard"),
    ("week6_disclosure_narrative.html", "Week 6 — Disclosure Narrative"),
])
index_body = f"""
<h1>GHG & Sustainability Disclosure — Practice Project</h1>
<p class="meta">Six-week sustainability consulting exercise &middot; five simulated clients across manufacturing, food &amp; beverage, construction, retail, and professional services &middot; GHG Protocol, materiality, TCFD, and CSRD frameworks</p>
<ul style="list-style:none;padding:0;display:flex;flex-direction:column;gap:0.9rem;">
{index_items}
</ul>
"""
page = PAGE.format(title="GHG Disclosure Practice Project", css=CSS, nav=build_nav("index.html"), body=index_body)
with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
    f.write(page)
print("wrote index.html")
