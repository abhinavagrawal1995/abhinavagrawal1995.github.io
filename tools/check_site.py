#!/usr/bin/env python3
"""Fast, offline site checks. No external requests."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_FILES = ["index.html", "llms.txt", "about.md", "README.md", "robots.txt", "sitemap.xml"]
BANNED = ["compaction", "ai safety", "table stakes", "boring is the goal", "\u2014"]
SLOP = [r"\bnot\b[^.<]{1,60},\s*it['\u2019]s\b", r"\bisn['\u2019]t\b[^.<]{1,60},\s*it['\u2019]s\b"]
SYNC = ["spec-driven", "custom agents", "deterministic", "verification",
        "pragmatictinkerer@gmail.com", "keep coding agents predictable"]
errors = []

texts = {}
for name in SITE_FILES:
    p = ROOT / name
    if not p.exists():
        errors.append(f"missing file: {name}"); continue
    texts[name] = p.read_text(encoding="utf-8")

for name, text in texts.items():
    low = text.lower()
    for term in BANNED:
        if term in low:
            errors.append(f"{name}: banned term {term!r}")
    for pat in SLOP:
        if re.search(pat, low):
            errors.append(f"{name}: contrastive-negation pattern {pat!r}")

for name in ["index.html", "llms.txt", "about.md"]:
    low = texts.get(name, "").lower()
    for kw in SYNC:
        if kw not in low:
            errors.append(f"{name}: out of sync, missing {kw!r}")

html = texts.get("index.html", "")
if not html.lstrip().lower().startswith("<!doctype html>"):
    errors.append("index.html: missing doctype")
for pat, label in [(r'<html lang="en">', "lang"), (r"<title>[^<]+</title>", "title"),
                   (r'<meta name="description" content="[^"]+">', "meta description"),
                   (r'<meta name="viewport"', "viewport")]:
    if not re.search(pat, html):
        errors.append(f"index.html: missing {label}")
if len(re.findall(r"<h1[\s>]", html)) != 1:
    errors.append("index.html: expected exactly one <h1>")

for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
    try:
        json.loads(block)
    except json.JSONDecodeError as e:
        errors.append(f"index.html: invalid JSON-LD: {e}")

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.imgs = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for attr in ("href", "src"):
            if d.get(attr):
                self.refs.append(d[attr])
        if tag == "img":
            self.imgs.append(d)

parser = Links(); parser.feed(html)
for img in parser.imgs:
    if not img.get("alt"):
        errors.append(f"index.html: img without alt: {img.get('src')}")
ids = set(re.findall(r'id="([^"]+)"', html))
for ref in parser.refs:
    if ref.startswith(("http://", "https://", "mailto:", "data:")):
        continue
    path, _, frag = ref.partition("#")
    if path and not (ROOT / path).exists():
        errors.append(f"index.html: broken internal link {ref}")
    if frag and frag not in ids:
        errors.append(f"index.html: missing anchor #{frag}")

if errors:
    print("\n".join("FAIL " + e for e in errors)); sys.exit(1)
print(f"OK: {len(SITE_FILES)} files, banned/slop/sync/JSON-LD/links/HTML checks passed")
