#!/usr/bin/env python3
from pathlib import Path
import json, re, hashlib, sys

ROOT = Path(__file__).resolve().parents[1]
styles_path = ROOT / "styles.html"
alias_path = ROOT / "styles" / "index.html"
index_path = ROOT / "index.html"
manifest_path = ROOT / "styles-manifest.json"

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

errors = []
styles_html = styles_path.read_text(encoding="utf-8")
alias_html = alias_path.read_text(encoding="utf-8")
index_html = index_path.read_text(encoding="utf-8")
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

card_re = re.compile(r'<article\s+class="card"\s+id="([^"]+)"')
cards = card_re.findall(styles_html)
alias_cards = card_re.findall(alias_html)
if len(cards) != 64:
    errors.append(f"Expected 64 style cards, found {len(cards)}")
if len(alias_cards) != 64:
    errors.append(f"Expected 64 style cards on /styles/, found {len(alias_cards)}")

posters = list((ROOT / "media/styles/p").glob("*.jpg"))
videos = list((ROOT / "media/styles/v").glob("*.mp4"))
if len(posters) != 64:
    errors.append(f"Expected 64 poster JPGs, found {len(posters)}")
if len(videos) != 64:
    errors.append(f"Expected 64 preview MP4s, found {len(videos)}")

for entry in manifest.get("styles", []):
    for key in ("poster", "video"):
        path = ROOT / entry[key]
        if not path.is_file():
            errors.append(f"Missing {key}: {entry[key]}")
            continue
        expected = entry.get(key + "_sha256")
        if expected and digest(path) != expected:
            errors.append(f"SHA-256 mismatch: {entry[key]}")

# Validate references inside both routes.
for markup, base, label in (
    (styles_html, ROOT, "styles.html"),
    (alias_html, alias_path.parent, "/styles/"),
):
    refs = re.findall(r'(?:poster|src)="([^"]+)"', markup)
    for ref in refs:
        if ref.startswith(("http://", "https://", "data:")):
            continue
        if ref.startswith("media/") or ref.startswith("../media/"):
            if not (base / ref).resolve().exists():
                errors.append(f"Broken {label} asset reference: {ref}")

# Every relative download linked from the home page must exist.
for href in re.findall(r'href="([^"]+)"', index_html):
    if href.startswith(("https://", "http://", "#", "mailto:", "tel:")):
        continue
    if href in ("./", "/"):
        continue
    local = href.split("#", 1)[0].split("?", 1)[0]
    if local and not (ROOT / local).exists():
        errors.append(f"Broken local homepage link: {href}")

if len(manifest.get("styles", [])) != 64:
    errors.append("styles-manifest.json does not contain 64 entries")

print(f"Style cards: {len(cards)}")
print(f"/styles/ alias cards: {len(alias_cards)}")
print(f"Poster JPGs: {len(posters)}")
print(f"Preview MP4s: {len(videos)}")
print(f"Manifest entries: {len(manifest.get('styles', []))}")
print("Homepage download links and page asset references: checked")
if errors:
    print("\nFAIL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("PASS: all original style assets, route aliases, and homepage links are present.")
