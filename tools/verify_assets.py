#!/usr/bin/env python3
from pathlib import Path
import json, re, hashlib, sys

ROOT = Path(__file__).resolve().parents[1]
styles_path = ROOT / "styles.html"
alias_path = ROOT / "styles" / "index.html"
index_path = ROOT / "index.html"
manifest_path = ROOT / "styles-manifest.json"

EXPECTED_MEDIA = 64
EXPECTED_PLACEHOLDERS = 12
EXPECTED_TOTAL = EXPECTED_MEDIA + EXPECTED_PLACEHOLDERS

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

card_re = re.compile(r'<article\s+class="card"\s+id="([^"]+)"([^>]*)>')
def read_cards(markup, label):
    cards = {}
    placeholders = []
    for sid, attrs in card_re.findall(markup):
        cards[sid] = attrs
        if 'data-placeholder="true"' in attrs:
            placeholders.append(sid)
    return cards, placeholders

cards, placeholders = read_cards(styles_html, "styles.html")
alias_cards, alias_placeholders = read_cards(alias_html, "/styles/")

if len(cards) != EXPECTED_TOTAL:
    errors.append(f"Expected {EXPECTED_TOTAL} style cards, found {len(cards)}")
if len(alias_cards) != EXPECTED_TOTAL:
    errors.append(f"Expected {EXPECTED_TOTAL} style cards on /styles/, found {len(alias_cards)}")
if len(placeholders) != EXPECTED_PLACEHOLDERS:
    errors.append(f"Expected {EXPECTED_PLACEHOLDERS} placeholder cards in styles.html, found {len(placeholders)}")
if len(alias_placeholders) != EXPECTED_PLACEHOLDERS:
    errors.append(f"Expected {EXPECTED_PLACEHOLDERS} placeholder cards on /styles/, found {len(alias_placeholders)}")
if len(cards) - len(placeholders) != EXPECTED_MEDIA:
    errors.append(f"Expected {EXPECTED_MEDIA} video cards in styles.html, found {len(cards) - len(placeholders)}")
if len(alias_cards) - len(alias_placeholders) != EXPECTED_MEDIA:
    errors.append(f"Expected {EXPECTED_MEDIA} video cards on /styles/, found {len(alias_cards) - len(alias_placeholders)}")

posters = list((ROOT / "media/styles/p").glob("*.jpg"))
videos = list((ROOT / "media/styles/v").glob("*.mp4"))
if len(posters) != EXPECTED_MEDIA:
    errors.append(f"Expected {EXPECTED_MEDIA} poster JPGs, found {len(posters)}")
if len(videos) != EXPECTED_MEDIA:
    errors.append(f"Expected {EXPECTED_MEDIA} preview MP4s, found {len(videos)}")

manifest_styles = manifest.get("styles", [])
media_entries = [s for s in manifest_styles if not s.get("placeholder")]
placeholder_entries = [s for s in manifest_styles if s.get("placeholder")]

if len(manifest_styles) != EXPECTED_TOTAL:
    errors.append(f"styles-manifest.json does not contain {EXPECTED_TOTAL} entries")
if len(placeholder_entries) != EXPECTED_PLACEHOLDERS:
    errors.append(f"styles-manifest.json does not contain {EXPECTED_PLACEHOLDERS} placeholder entries")
if len(media_entries) != EXPECTED_MEDIA:
    errors.append(f"styles-manifest.json does not contain {EXPECTED_MEDIA} media entries")
if manifest.get("style_count") != len(manifest_styles):
    errors.append("styles-manifest.json style_count does not match styles length")

for entry in media_entries:
    sid = entry.get("id")
    if sid not in cards:
        errors.append(f"Manifest style {sid} missing from styles.html")
    for key in ("poster", "video"):
        rel = entry.get(key)
        if not rel:
            errors.append(f"Missing {key} path for media style {sid}")
            continue
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"Missing {key}: {rel}")
            continue
        expected = entry.get(key + "_sha256")
        if expected and digest(path) != expected:
            errors.append(f"SHA-256 mismatch: {rel}")

for entry in placeholder_entries:
    sid = entry.get("id")
    if sid not in cards:
        errors.append(f"Manifest placeholder {sid} missing from styles.html")
    if entry.get("poster") is not None or entry.get("video") is not None:
        errors.append(f"Placeholder style {sid} should not declare poster/video files")
    for key in ("motif", "hue", "loop"):
        if key not in entry:
            errors.append(f"Placeholder style {sid} missing manifest field {key}")
    for label, markup_cards in (("styles.html", cards), ("/styles/", alias_cards)):
        attrs = markup_cards.get(sid, "")
        if 'data-placeholder="true"' not in attrs:
            errors.append(f"Placeholder style {sid} not marked data-placeholder in {label}")
        kind_attr = re.search(r'data-kind="([^"]+)"', attrs)
        if kind_attr and kind_attr.group(1) != entry.get("kind"):
            errors.append(f"Placeholder style {sid} kind mismatch in {label}")

# Validate every local reference (media, CSS, fonts, favicon, links) inside both routes.
for markup, base, label in (
    (styles_html, ROOT, "styles.html"),
    (alias_html, alias_path.parent, "/styles/"),
):
    refs = re.findall(r'(?:poster|src|href)="([^"]+)"', markup)
    for ref in refs:
        if ref.startswith(("http://", "https://", "data:", "mailto:", "tel:", "#")):
            continue
        local = ref.split("#", 1)[0].split("?", 1)[0]
        if not local:
            continue
        if not (base / local).resolve().exists():
            errors.append(f"Broken {label} asset reference: {ref}")

# Check placeholder CSS actually references the copied catalog assets.
placeholder_css = ROOT / "assets/catalog/placeholder.css"
for rel in (
    "assets/catalog/placeholder.css",
    "assets/catalog/css/main.css",
    "assets/catalog/js/main.js",
    "assets/catalog/favicon.svg",
    "assets/catalog/fonts/bricolage-grotesque-latin-standard-normal.woff2",
    "assets/catalog/fonts/OFL.txt",
    "assets/catalog/media/p/.gitkeep",
    "assets/catalog/media/v/.gitkeep",
):
    if not (ROOT / rel).is_file():
        errors.append(f"Missing copied catalog asset: {rel}")
if placeholder_css.is_file():
    css = placeholder_css.read_text(encoding="utf-8")
    for needle in ("bricolage-grotesque-latin-standard-normal.woff2", ".ph {", "@keyframes spin"):
        if needle not in css:
            errors.append(f"placeholder.css missing expected content: {needle}")

# Every relative download linked from the home page must exist.
for href in re.findall(r'href="([^"]+)"', index_html):
    if href.startswith(("https://", "http://", "#", "mailto:", "tel:")):
        continue
    if href in ("./", "/"):
        continue
    local = href.split("#", 1)[0].split("?", 1)[0]
    if local and not (ROOT / local).exists():
        errors.append(f"Broken local homepage link: {href}")

print(f"Style cards: {len(cards)} ({len(placeholders)} placeholder + {len(cards) - len(placeholders)} video)")
print(f"/styles/ alias cards: {len(alias_cards)} ({len(alias_placeholders)} placeholder)")
print(f"Poster JPGs: {len(posters)}")
print(f"Preview MP4s: {len(videos)}")
print(f"Manifest entries: {len(manifest_styles)} ({len(placeholder_entries)} placeholder + {len(media_entries)} media)")
print("Catalog assets, page asset references, and homepage download links: checked")
if errors:
    print("\nFAIL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("PASS: all original style assets, 12 placeholder styles, route aliases, and homepage links are present.")
