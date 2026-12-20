# Contributing to ConTeXt-Awesome

Every sample and template in `ConTeXt-Awesome` should be **clean, reproducible on ConTeXt LMTX, deduplicated, and self-documenting** for both human publishers and AI coding agents.

## Adding a New Sample or Template

1. **Choose the right folder** (kebab-case only, no spaces):
   - `samples/typography/<slug>/` — fonts, footnotes, diacritics, per-page styling, RTL/LTR scripts
   - `samples/graphics-and-frames/<slug>/` — MetaPost figures, overlays, ornaments, patterns, multi-page frames
   - `samples/lists-and-environments/<slug>/` — itemize styles, custom symbols, callouts
   - `samples/documents-and-forms/<slug>/` — exams, interactive AcroForm PDFs, planners, book covers, e-books
   - `templates/<slug>/` — complete multi-section document/book templates
2. **Use `main.ctx` as the entrypoint.** Load shared fonts/symbols/patterns with:
   ```tex
   \input{../../../shared/SearchPaths.ctx} % or ../../shared/SearchPaths.ctx inside templates/
   \input{FontsLoader.ctx}
   ```
3. **Follow [ASSETS.md](ASSETS.md):**
   - Reuse open fonts and textures from `shared/` instead of duplicating them.
   - Keep sample-specific images inside `<slug>/assets/` (≤ 2 MB each, unique SHA-256) and add their ALP ledger under `design-log/`.
   - Never commit `.pdf`, `.tuc`, TeX `.log`, or backup files.
4. **Write a real, source-accurate `README.md`** containing these four required sections:
   - `## Overview`
   - `## Key ConTeXt Tricks` (with annotated code excerpts from your actual `.ctx` files!)
   - `## Build`
   - `## AI Agent Reuse Hints`
5. **Register the entry in `catalog.json`** with accurate `id`, `title`, `category`, `path`, `language`, `direction`, `techniques`, and `summary`.
6. **Verify and compile before opening a PR:**
   ```bash
   python3 build.py --verify
   python3 build.py --sample <your-slug> --thumbnails
   python3 -m unittest discover -s tests -v
   ```
