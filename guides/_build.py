#!/usr/bin/env python3
"""Builds the static Guides pages (good for SEO: plain HTML, no JS needed).
Run from anywhere:  python3 website/v2/guides/_build.py
Writes guides/index.html, guides/<slug>/index.html, guides/cards.html (home page snippet) and guides/sitemap.xml."""
import html, json, math, os, re, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, HERE)
from _articles import ARTICLES

SITE = "https://www.habitbit.app"      # canonical host once v2 goes live at the root
BASE = "/guides/"                       # public path of this folder after launch
APP = "https://apps.apple.com/app/id6755720599"
CSS_V = "5"

def words(s): return len(re.sub(r"<[^>]+>", " ", s).split())
def read_min(a): return max(3, math.ceil(words(a["body"]) / 220))
def nice_date(d): return datetime.date.fromisoformat(d).strftime("%b %-d, %Y")
def label(a): return a["cat"]
def h(s): return html.escape(s, quote=True)

def hash01(i):
    x = math.sin(i * 127.1 + 311.7) * 43758.5453
    return x - math.floor(x)

def minigrid(a, cols=26):
    cells = []
    for i in range(cols * 3):
        v = hash01(i + a["no"] * 101)
        lvl = 0 if v < 0.22 else 1 if v < 0.45 else 2 if v < 0.72 else 3
        cells.append(f'<i class="g{lvl}"></i>')
    return f'<div class="minigrid" aria-hidden="true">{"".join(cells)}</div>'

def card(a, prefix):
    return f'''<a class="guide-card" href="{prefix}{a["slug"]}/" style="--c:{a["color"]}">
    <div class="guide-cover"><img src="{prefix}img/{a["img"]}-800.jpg?v=3" alt="" width="800" height="450" loading="lazy"></div>
    <div class="guide-meta">
        <p class="guide-label">{h(label(a))}</p>
        <h3>{h(a["title"])}</h3>
        <p class="guide-info">{read_min(a)} min read · {nice_date(a["date"])}</p>
    </div>
</a>'''

def head(title, desc, canonical, css_prefix, og_img=None, extra=""):
    og = f'<meta property="og:image" content="{og_img}">\n    <meta name="twitter:image" content="{og_img}">' if og_img else ""
    return f'''<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{h(title)}</title>
    <meta name="description" content="{h(desc)}">
    <link rel="canonical" href="{canonical}">
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="HabitBit">
    <meta property="og:title" content="{h(title)}">
    <meta property="og:description" content="{h(desc)}">
    <meta property="og:url" content="{canonical}">
    {og}
    <meta name="twitter:card" content="summary_large_image">
    <meta name="theme-color" content="#08090a">
    <link rel="icon" type="image/png" href="{css_prefix}habitbit.png">
    <link rel="stylesheet" href="{css_prefix}site.css?v=18">
    <link rel="stylesheet" href="{css_prefix}guides/guides.css?v={CSS_V}">
    {extra}
</head>
<body class="guides-page">
    <header class="nav">
        <a class="nav-brand" href="{css_prefix}"><img src="{css_prefix}habitbit.png" alt="" width="30" height="30"><span>HabitBit</span></a>
        <nav class="nav-links" aria-label="Primary">
            <a href="{css_prefix}#hero">App</a>
            <a href="{css_prefix}#features">Features</a>
            <a href="{css_prefix}guides/">Guides</a>
            <a href="{css_prefix}#faq">FAQ</a>
        </nav>
        <a class="pill pill-small" href="{APP}" target="_blank" rel="noopener">Get the app</a>
    </header>
'''

def foot(prefix):
    return f'''
    <footer class="footer">
        <div class="footer-row">
            <a href="mailto:alpsudilbilir@gmail.com" class="footer-mail">Support</a>
            <div class="footer-links"><a href="{prefix}guides/">Guides</a><a href="{prefix}privacy.html">Privacy</a><a href="{prefix}tos.html">Terms</a></div>
        </div>
        <p class="giant" aria-hidden="true">HabitBit</p>
        <p class="footer-copy">© 2026 HabitBit. Made by Alpsu Dilbilir. Motivation will not change your life. Habits will.</p>
    </footer>
</body>
</html>
'''

def article_page(a):
    url = f"{SITE}{BASE}{a['slug']}/"
    img = f"{SITE}{BASE}img/{a['img']}.jpg"
    toc = re.findall(r"<h2>(.*?)</h2>", a["body"])
    body = a["body"]
    for t in toc:
        body = body.replace(f"<h2>{t}</h2>", f'<h2 id="{re.sub(r"[^a-z0-9]+", "-", re.sub("<[^>]+>", "", t).lower()).strip("-")}">{t}</h2>', 1)
    toc_html = "".join(f'<li><a href="#{re.sub(r"[^a-z0-9]+", "-", re.sub("<[^>]+>", "", t).lower()).strip("-")}">{t}</a></li>' for t in toc)
    link = lambda u: f' <a href="{u}" rel="nofollow noopener" target="_blank">Link</a>' if u else ""
    srcs = "".join(f"<li>{h(s)}{link(u)}</li>" for s, u in a["sources"])
    related = [b for b in ARTICLES if b["slug"] != a["slug"]][:3]
    ld = [{
        "@context": "https://schema.org", "@type": "Article",
        "headline": a["title"], "description": a["description"], "image": [img],
        "datePublished": a["date"], "dateModified": a["date"],
        "author": {"@type": "Person", "name": "Alpsu Dilbilir"},
        "publisher": {"@type": "Organization", "name": "HabitBit", "logo": {"@type": "ImageObject", "url": f"{SITE}/habitbit.png"}},
        "mainEntityOfPage": url,
    }, {
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "HabitBit", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{SITE}{BASE}"},
            {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]
    }, {
        "@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{
            "@type": "Question", "name": a["title"], "acceptedAnswer": {"@type": "Answer", "text": a["answer"]}}]
    }]
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return head(f'{a["title"]} | HabitBit Guides', a["description"], url, "../../", img, extra) + f'''
    <main class="article" style="--c:{a["color"]}">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">HabitBit</a><span>/</span><a href="../">Guides</a></nav>
        <header class="article-head">
            <p class="guide-label">{h(label(a))}</p>
            <h1>{h(a["title"])}</h1>
            <p class="article-dek">{h(a["description"])}</p>
            <p class="guide-info">{read_min(a)} min read · {nice_date(a["date"])} · By Alpsu Dilbilir</p>
        </header>
        <figure class="article-cover"><img src="../img/{a["img"]}.jpg?v=3" alt="" width="1600" height="900"></figure>
        <div class="article-grid">
            <aside class="article-toc"><p>On this page</p><ol>{toc_html}</ol></aside>
            <article class="article-body">
                <div class="quick-answer"><p class="guide-label">Quick answer</p><p>{h(a["answer"])}</p></div>
                {body}
                <div class="article-cta">
                    <div>
                        <h2>Start with one square.</h2>
                        <p>HabitBit turns each check-in into a square, so you can see your week, month and year at a glance. Free on iPhone.</p>
                    </div>
                    <a class="pill" href="{APP}" target="_blank" rel="noopener"><svg class="apple" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>Download on the App Store</a>
                </div>
                <section class="sources"><h2 id="sources">Sources</h2><ol>{srcs}</ol></section>
            </article>
        </div>
        <section class="related">
            <h2>Keep reading</h2>
            <div class="guide-grid">{"".join(card(b, "../") for b in related)}</div>
        </section>
    </main>''' + foot("../../")

def index_page():
    url = f"{SITE}{BASE}"
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "HabitBit Guides", "url": url,
          "mainEntity": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "url": f"{SITE}{BASE}{a['slug']}/", "name": a["title"]} for i, a in enumerate(ARTICLES)]}}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return head("Habit guides: science-backed ways to build habits | HabitBit", "Short, practical guides on building habits that last: how long habits take, what to do after a missed day, habit stacking, visual tracking and focus sessions.", url, "../", f"{SITE}{BASE}img/start-small.jpg", extra) + f'''
    <main class="guides-index">
        <header class="guides-hero">
            <p class="kicker">HabitBit Guides</p>
            <h1 class="mega">Small steps,<br>well explained.</h1>
            <p>Practical, research-backed guides on building habits that last. No hype, no 21-day myths.</p>
        </header>
        <div class="guide-grid">{"".join(card(a, "") for a in ARTICLES)}</div>
    </main>''' + foot("../")

def home_cards():
    return f'''        <!-- Guides (generated by guides/_build.py) -->
        <section class="guides-home" id="guides">
            <div class="guides-home-head">
                <p class="kicker">Guides</p>
                <h2 class="mega">Learn the habit,<br>not just the app.</h2>
            </div>
            <div class="guide-grid">{"".join(card(a, "guides/") for a in ARTICLES[:3])}</div>
            <a class="all-guides" href="guides/">All guides <span aria-hidden="true">→</span></a>
        </section>
'''

def sitemap():
    urls = [f"{SITE}{BASE}"] + [f"{SITE}{BASE}{a['slug']}/" for a in ARTICLES]
    items = "".join(f"<url><loc>{u}</loc><lastmod>{max(a['date'] for a in ARTICLES)}</lastmod></url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>\n'

for a in ARTICLES:
    os.makedirs(os.path.join(HERE, a["slug"]), exist_ok=True)
    open(os.path.join(HERE, a["slug"], "index.html"), "w").write(article_page(a))
open(os.path.join(HERE, "index.html"), "w").write(index_page())
# guide URLs are listed in the root sitemap.xml

# splice the 3 latest guides into the home page, between the markers
home = os.path.join(HERE, "..", "index.html")
s = open(home).read()
block = home_cards()
if "<!-- Guides (generated" in s:
    s = re.sub(r"        <!-- Guides \(generated.*?</section>\n", lambda m: block, s, flags=re.S)
else:
    s = s.replace('        <section class="faq" id="faq">', block + "\n" + '        <section class="faq" id="faq">', 1)
if 'guides/guides.css' not in s:
    s = s.replace('<link rel="stylesheet" href="site.css?v=18">', f'<link rel="stylesheet" href="site.css?v=17">\n    <link rel="stylesheet" href="guides/guides.css?v={CSS_V}">')
s = re.sub(r'guides/guides\.css\?v=\d+', f'guides/guides.css?v={CSS_V}', s)
if '<a href="#guides">Guides</a>' not in s:
    s = s.replace('<a href="#faq">FAQ</a>', '<a href="#guides">Guides</a>\n            <a href="#faq">FAQ</a>', 1)
open(home, "w").write(s)
print("built", len(ARTICLES), "guides:", ", ".join(f'{a["slug"]} ({read_min(a)} min)' for a in ARTICLES))
