#!/usr/bin/env python3
"""Build AgelessMind.html, the readable and searchable Ageless Mind Workout Handbook, from data/ageless-en.json.

The words are the handbook's own (the same file as cognitivewell.org/ageless/en.json); the slide version of the
handbook is AgelessMind-deck.html. Every word is in the HTML itself, so search engines read the whole handbook
without running a script.

    python3 scripts/build-ageless.py           # write AgelessMind.html
    python3 scripts/build-ageless.py --check   # exit 1 when AgelessMind.html differs from the data
"""
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://noahtech.health"
URL = SITE + "/AgelessMind.html"
OUT = ROOT / "AgelessMind.html"
TITLE = "Ageless Mind Workout Handbook: 13 Gentle Exercises for Older Adults | Noah Tech"
DESCRIPTION = (
    "A free, gentle workout for older adults, adapted from the National Institute on Aging: 6 strength, "
    "3 balance and 4 flexibility exercises with photos and step-by-step instructions you can do at home."
)
# Slides 2 to 15 of the handbook are the exercises; each has one photo, in order (cognitivewell ageless-deck.js).
FIRST_EXERCISE, LAST_EXERCISE = 2, 15
GROUPS = [("strength", "Strength"), ("balance", "Balance"), ("flex", "Flexibility")]


def esc(s):
    return html.escape(str(s), quote=True)


def group_of(kicker):
    k = kicker.lower()
    if k.startswith("strength"):
        return "strength"
    if k.startswith("balance"):
        return "balance"
    return "flex"


def slug(title):
    return "".join(c if c.isalnum() else "-" for c in title.lower()).strip("-").replace("--", "-")


def build(data):
    ui, slides = data["ui"], data["slides"]
    ready, closing = slides[1], slides[-1]
    exercises = []
    for i in range(FIRST_EXERCISE, LAST_EXERCISE + 1):
        s = slides[i]
        exercises.append({**s, "img": f"img/ageless/ex{i - FIRST_EXERCISE + 1}.jpg", "id": slug(s["title"]), "group": group_of(s["kicker"])})

    how_to = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": "Ageless Mind Workout Handbook",
        "description": DESCRIPTION,
        "url": URL,
        "inLanguage": "en",
        "totalTime": "PT30M",
        "tool": [{"@type": "HowToTool", "name": n} for n in ["Two tennis balls", "A sturdy chair with arms", "A towel", "Two equal light weights (1–2 lb, or soup cans)"]],
        "step": [
            {"@type": "HowToStep", "name": e["title"], "url": URL + "#" + e["id"], "image": SITE + "/" + e["img"], "text": " ".join(e.get("steps", []))}
            for e in exercises
        ],
        "publisher": {"@type": "Organization", "name": "Noah Tech, Corp.", "url": SITE + "/"},
        "isBasedOn": {
            "@type": "CreativeWork",
            "name": "Workout to Go: A Sample Exercise Routine from the National Institute on Aging at NIH (Go4Life)",
            "identifier": "NIH Publication No. 11-4258",
            "publisher": {"@type": "Organization", "name": "National Institute on Aging"},
        },
    }
    crumbs = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Noah Tech", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Ageless Mind Workout Handbook", "item": URL},
        ],
    }

    def exercise_html(e):
        parts = [f'<article class="ex" id="{esc(e["id"])}">',
                 f'<img src="{esc(e["img"])}" width="900" height="900" loading="lazy" decoding="async" alt="{esc(e["title"])}: an older adult doing the exercise">',
                 '<div>', f'<p class="kicker">{esc(e["kicker"])}</p>', f'<h3>{esc(e["title"])}</h3>']
        if e.get("lead"):
            parts.append(f'<p>{esc(e["lead"])}</p>')
        if e.get("steps"):
            parts.append("<ol>" + "".join(f"<li>{esc(x)}</li>" for x in e["steps"]) + "</ol>")
        for key, label in (("tip", ui["tip"]), ("note", "Note")):
            if e.get(key):
                parts.append(f'<p class="tip"><strong>{esc(label)}:</strong> {esc(e[key])}</p>')
        parts.append("</div></article>")
        return "".join(parts)

    sections = []
    for key, name in GROUPS:
        items = [e for e in exercises if e["group"] == key]
        sections.append(f'<section aria-labelledby="h-{key}"><h2 id="h-{key}">{esc(name)} exercises</h2>' + "".join(exercise_html(e) for e in items) + "</section>")

    toc = "".join(f'<li><a href="#{esc(e["id"])}">{esc(e["title"])}</a></li>' for e in exercises)
    ready_items = "".join(f"<li><strong>{esc(it['h'])}.</strong> {esc(it['t'])}</li>" for it in ready["items"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESCRIPTION)}">
<link rel="canonical" href="{URL}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="author" content="Noah Tech, Corp.">
<meta name="theme-color" content="#0ABAB5">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Noah Tech">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="Ageless Mind Workout Handbook">
<meta property="og:description" content="{esc(ui["shareText"])}">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Ageless Mind Workout Handbook">
<meta name="twitter:description" content="{esc(ui["shareText"])}">
<meta name="twitter:image" content="{SITE}/img/og-image.jpg">
<link rel="icon" href="img/favicon.png" type="image/png">
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a9e1be59fa0141a7bda52531a80e35d3"}}'></script><!-- End Cloudflare Web Analytics --><script defer src='https://seohub.meet50hub.workers.dev/t.js'></script>
<script type="application/ld+json">{json.dumps(how_to, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>
<style>
*{{box-sizing:border-box}}body{{margin:0;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;color:#1d2b2b;background:#fff}}
a{{color:#007A7C}}.wrap{{max-width:880px;margin:0 auto;padding:0 20px}}
header.top{{background:#0ABAB5;color:#fff}}header.top .wrap{{display:flex;justify-content:space-between;align-items:center;padding:14px 20px}}
header.top a{{color:#fff;text-decoration:none;font-weight:600}}
.hero{{background:#E6F7F6;padding:40px 0 32px}}.hero h1{{margin:0 0 8px;font-size:2rem;line-height:1.2;color:#00575A}}
.hero .sub{{margin:0 0 12px;font-weight:600;color:#007A7C}}.btn{{display:inline-block;margin-top:8px;padding:10px 18px;border-radius:8px;background:#007A7C;color:#fff;text-decoration:none;font-weight:600}}
nav.toc ol{{columns:2;padding-left:20px}}h2{{color:#00575A;margin:40px 0 8px;border-bottom:2px solid #81D8D0;padding-bottom:6px}}
.ex{{display:grid;grid-template-columns:minmax(0,260px) 1fr;gap:20px;align-items:start;padding:20px 0;border-bottom:1px solid #e3eeee}}
.ex img{{width:100%;height:auto;border-radius:10px;background:#f2f7f7}}.ex h3{{margin:0 0 6px;font-size:1.25rem}}
.kicker{{margin:0;font-size:.85rem;letter-spacing:.04em;text-transform:uppercase;color:#007A7C}}.tip{{background:#F3FBFA;border-left:4px solid #0ABAB5;padding:8px 12px}}
footer{{margin-top:40px;padding:24px 0;background:#f4f7f7;font-size:.9rem;color:#4d5f5f}}
@media(max-width:620px){{.ex{{grid-template-columns:1fr}}nav.toc ol{{columns:1}}.hero h1{{font-size:1.6rem}}}}
</style>
</head>
<body>
<header class="top"><div class="wrap"><a href="/">Noah Tech</a><a href="AgelessMind-deck.html">Slides</a></div></header>
<main>
<div class="hero"><div class="wrap">
<h1>Ageless Mind Workout Handbook</h1>
<p class="sub">13 gentle exercises for strength, balance and flexibility</p>
<p>{esc(ui["coverLead"])}</p>
<a class="btn" href="AgelessMind-deck.html">Open the slide version</a>
</div></div>
<div class="wrap">
<section aria-labelledby="h-ready"><h2 id="h-ready">{esc(ready["title"])}</h2><p>{esc(ready["lead"])}</p><ul>{ready_items}</ul></section>
<nav class="toc" aria-label="Exercises"><h2>The exercises</h2><ol>{toc}</ol></nav>
{"".join(sections)}
<section aria-labelledby="h-more"><h2 id="h-more">{esc(closing["title"])}</h2><p>{esc(closing["lead"])}</p></section>
<p><small><strong>{esc(ui["sourceLabel"])}:</strong> {esc(ui["source"])}</small></p>
</div>
</main>
<footer><div class="wrap">{esc(ui["copyright"])} · <a href="/">noahtech.health</a> · <a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a></div></footer>
</body>
</html>
"""


def main():
    data = json.loads((ROOT / "data" / "ageless-en.json").read_text(encoding="utf-8"))
    page = build(data)
    if "--check" in sys.argv:
        same = OUT.exists() and OUT.read_text(encoding="utf-8") == page
        print("AgelessMind.html matches data/ageless-en.json" if same else "AgelessMind.html is out of date: run scripts/build-ageless.py")
        sys.exit(0 if same else 1)
    OUT.write_text(page, encoding="utf-8")
    print("wrote AgelessMind.html", len(page), "bytes")


if __name__ == "__main__":
    main()
