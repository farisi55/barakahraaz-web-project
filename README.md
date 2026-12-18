# Barakahraaz Reel Skill — Local Website Package

This package integrates the source files and assets supplied in `barakahraaz-styles-clone.zip`, plus 12 additional placeholder styles and their assets from `styles-catalog`.

## Run locally

Requires Python 3 (or any static HTTP server).

```bash
python -m http.server 4173
```

Open:

- Home: http://localhost:4173/
- Original style library (clean route): http://localhost:4173/styles/
- Original style library (direct HTML): http://localhost:4173/styles.html
- Setup guide viewer: http://localhost:4173/guide.html

Do not open `styles.html` by double-clicking when you want video playback to work reliably. Use the local HTTP server.

## What's included

- `index.html` — original homepage HTML supplied in the archive.
- `styles.html` — style library HTML supplied in the archive, extended with 12 new placeholder style cards.
- `styles/index.html` — clean-route alias of `styles.html`.
- `media/styles/p/` — 64 original JPG poster frames.
- `media/styles/v/` — 64 original looping MP4 previews.
- `assets/catalog/` — assets copied from `styles-catalog` (CSS, JS, Bricolage Grotesque font, favicon). `assets/catalog/placeholder.css` holds the CSS/SVG placeholder clip animations used by the 12 new styles.
- `guide.html` — local viewer for the original setup guide.
- `setup-guide.pdf` and `setup-guide.md` — original PDF and agent-readable Markdown guide.
- `reel-skill-chat.zip`, `skill-chat-version.zip`, `skill-full-version.zip`, `skill-samples.zip` — downloadable original skill packages.
- `chat-project-instructions.md` and `.txt` — setup instructions and a plain-text companion.
- `styles-manifest.json` — all 76 style names, categories, prompts, asset paths, dimensions, sizes, and SHA-256 checksums (64 original media styles + 12 placeholder styles).

## Style Library fidelity

The `styles.html` page starts from the uploaded source archive and contains 76 style cards: the original 64 cards with their inline CSS/JavaScript, names/descriptions/use cases/copy prompts and local JPG/MP4 references, plus 12 new styles from `styles-catalog` (`orbit`, `gelombang`, `riak`, `titik`, `gunung`, `garis-tunggal`, `kelopak`, `batang`, `diagonal`, `susun-kata`, `huruf-besar`, `teks-berjalan`). The original intersection-observer behavior is preserved: preview videos start when their cards enter view and pause when they leave view. Filters and clipboard actions work across all 76 cards.

The 12 new styles use the catalog's CSS/SVG placeholder clips (no video files were supplied in `styles-catalog`), animated while their cards are in view. Filters show All (76), Picture (63), and Type (13).

## External font dependency

The original HTML requests Archivo Black and Space Grotesk from Google Fonts. An internet connection is required to load those exact web fonts. When offline, the browser falls back to system fonts; layout and media still load locally. The 12 placeholder clips use a local copy of Bricolage Grotesque from `assets/catalog/fonts/`.

## Files and local links

All download links used by the supplied homepage are present in the project root. The `.txt` instructions file is a byte-for-byte copy of the supplied Markdown instructions, provided because the homepage links to both extensions.

## Integrity checks

Run:

```bash
python tools/verify_assets.py
```

The verifier checks:
- 76 style cards in `styles.html` and `/styles/` (64 original + 12 placeholder);
- 64 poster JPGs and 64 MP4 videos;
- every original card's referenced poster and video exists;
- the 12 placeholder cards and their manifest entries are valid;
- copied catalog assets under `assets/catalog/` exist and are referenced;
- home-page local download links resolve;
- SHA-256 values in `styles-manifest.json` match the local asset files.

## Attribution

The original site and supplied assets are credited to `@barakahraaz`. This package is a local reproduction for development/reference. It is not an official Anthropic product and is not affiliated with Anthropic.
