#!/usr/bin/env python3
"""Builds the 9 localized home pages (tr/, de/, ...) from the English index.html.
Body text comes from _i18n.py; each page keeps its own localized SEO head (description, hreflang,
canonical, structured data) from the last version of the old site (commit 4cfc3d3).
Also writes the language switcher into every page's footer, the English one included.
Run from the website folder:  python3 _build_langs.py"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _i18n import LANGS

OLD_SITE = "4cfc3d3"
ORDER = [("en", "English")] + [(k, v["_name"]) for k, v in LANGS.items()]

def switcher(current, to_root):
    links = []
    for code, name in ORDER:
        href = to_root + ("" if code == "en" else code + "/")
        if href == "": href = "./"
        cur = ' aria-current="page"' if code == current else ""
        links.append(f'<a href="{href}" hreflang="{code}" lang="{code}"{cur}>{name}</a>')
    return '<nav class="lang-switch" aria-label="Language">' + "".join(links) + "</nav>"

def put_switcher(html, current, to_root):
    sw = switcher(current, to_root)
    if '<nav class="lang-switch"' in html:
        return re.sub(r'<nav class="lang-switch".*?</nav>', lambda m: sw, html, flags=re.S)
    return html.replace('        <p class="giant" aria-hidden="true">HabitBit</p>', "        " + sw + '\n        <p class="giant" aria-hidden="true">HabitBit</p>', 1)

def old_head(code):
    src = subprocess.run(["git", "show", f"{OLD_SITE}:{code}/index.html"], cwd=HERE, capture_output=True, text=True, check=True).stdout
    head = src[src.index("<head>") + 6: src.index("</head>")]
    keep = []
    for line in head.splitlines(keepends=True):
        if re.search(r'<meta charset|name="viewport"|classList\.add\(.js.\)|<title>|rel="preload"|rel="stylesheet"|name="theme-color"', line):
            continue
        keep.append(line)
    return "".join(keep)

def prefix_paths(html):
    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"(https?:|mailto:|#|\.\./|data:|/)", url) or url == "":
            return m.group(0)
        return f'{attr}="../{url}"'
    return re.sub(r'\b(src|href|poster)="([^"]*)"', fix, html)

def translate(html, t):
    for en, loc in sorted(((k, v) for k, v in t.items() if not k.startswith("_")), key=lambda kv: -len(kv[0])):
        if en.startswith(" ") or en.endswith(" "):
            html = html.replace(en, loc)
        html = html.replace(f">{en}<", f">{loc}<").replace(f'"{en}"', f'"{loc}"')
    return html

root_path = os.path.join(HERE, "index.html")
root = open(root_path).read()
root = put_switcher(root, "en", "")
open(root_path, "w").write(root)

body = root[root.index("<body>"):]
for code, t in LANGS.items():
    page_body = put_switcher(prefix_paths(translate(body, t)), code, "../")
    css_js = re.findall(r'\s*<link rel="stylesheet"[^>]*>', root[:root.index("</head>")])
    head = ('<!doctype html>\n<html lang="' + code + '">\n<head>\n    <meta charset="utf-8">\n'
            '    <meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'    <title>{t["_title"]}</title>\n    <meta name="theme-color" content="#08090a">\n' + old_head(code) +
            prefix_paths("".join(css_js)) + "\n</head>\n")
    os.makedirs(os.path.join(HERE, code), exist_ok=True)
    open(os.path.join(HERE, code, "index.html"), "w").write(head + page_body)
    left = [s for s in re.findall(r">([A-Z][a-z][^<>]{6,})<", page_body) if s.strip() and s not in t.values()]
    print(code, "built", "| untranslated?", [s for s in left if not re.search(r"habit|Habit|Pomodoro|Spectacular|didn’t expect", s)][:6])
