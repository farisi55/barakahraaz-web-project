# Barakahraaz Reel Skill — Local Website Package

This package integrates the source files and assets supplied in `barakahraaz-styles-clone.zip`.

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
- `styles.html` — original style library HTML supplied in the archive, preserved rather than redrawn.
- `media/styles/p/` — 64 original JPG poster frames.
- `media/styles/v/` — 64 original looping MP4 previews.
- `guide.html` — local viewer for the original setup guide.
- `setup-guide.pdf` and `setup-guide.md` — original PDF and agent-readable Markdown guide.
- `reel-skill-chat.zip`, `skill-chat-version.zip`, `skill-full-version.zip`, `skill-samples.zip` — downloadable original skill packages.
- `chat-project-instructions.md` and `.txt` — setup instructions and a plain-text companion.
- `styles-manifest.json` — all 64 style names, categories, prompts, asset paths, dimensions, sizes, and SHA-256 checksums.

## Style Library fidelity

The `styles.html` page is taken directly from the uploaded source archive. It contains 64 style cards, the source's inline CSS and JavaScript, the original card names/descriptions/use cases/copy prompts, and local references to the matching JPG and MP4 files. The original intersection-observer behavior is preserved: preview videos start when their cards enter view and pause when they leave view. Filters and clipboard actions are also provided by the source page itself.

There is no hand-authored replacement animation in this page. Preview visuals come from the supplied original MP4 files.

## External font dependency

The original HTML requests Archivo Black and Space Grotesk from Google Fonts. An internet connection is required to load those exact web fonts. When offline, the browser falls back to system fonts; layout and media still load locally.

## Files and local links

All download links used by the supplied homepage are present in the project root. The `.txt` instructions file is a byte-for-byte copy of the supplied Markdown instructions, provided because the homepage links to both extensions.

## Integrity checks

Run:

```bash
python tools/verify_assets.py
```

The verifier checks:
- 64 style cards in `styles.html`;
- 64 poster JPGs and 64 MP4 videos;
- every card's referenced poster and video exists;
- home-page local download links resolve;
- SHA-256 values in `styles-manifest.json` match the local asset files.

## Attribution

The original site and supplied assets are credited to `@barakahraaz`. This package is a local reproduction for development/reference. It is not an official Anthropic product and is not affiliated with Anthropic.
