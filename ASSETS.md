# Binary Asset Policy & Asset Ledger Protocol (`git-alp`)

`ConTeXt-Awesome` separates **plain-text ConTeXt source recipes** from **compiled PDFs** and **versioned binary assets** so the repository stays fast to clone, reproducible in CI, and free of duplicate bloat.

## 1. Where Each File Type Belongs

| Artifact Type | Tracked in Git? | Tracked in `design-log/` (ALP)? | Published in GitHub Releases? |
| :--- | :---: | :---: | :---: |
| `.ctx`, `.tex`, `.lfg`, `.lua`, `.bib`, `.yaml`, `.py`, `.md`, `catalog.json` | Yes | No | Yes (`sources.zip` / `.tar.gz`) |
| Compiled PDFs (`outputs/*.pdf`) & thumbnails (`outputs/previews/*.png`) | **No** | No | **Yes** (individual flagship PDFs + `pdfs.zip` + `previews.zip`) |
| Shared open fonts (`shared/fonts/**`) & symbol packs (`shared/symbols/**`) | Lean curated open set | **Yes** (SHA-256 ledger) | **Yes** (`assets.zip`) |
| Sample-specific artwork (`assets/*.png`, `assets/*.svg`, AI QR codes, textures) | Lean optimized set | **Yes** (SHA-256 ledger) | **Yes** (`assets.zip`) |
| Heavy raw design files (`.xcf`, `.kra`, `.psd`, `.blend`) | **No** | **Yes** (cloud vault via `git alp`) | No |

## 2. Hard Hygiene Rules (Enforced Automatically by `build.py --verify` & CI)

1. **Zero Duplicate Binaries (SHA-256 Deduplication):**
   Every font, texture, icon, or image in the repository must exist in **exactly one canonical path**. Shared fonts (`Vazirmatn`, `Parastoo`, `Lora`, `Alan Sans`, `PT Sans`, `Twemoji Mozilla`, `Nahid`, `Montserrat`) live exclusively in `shared/fonts/`; reusable textures (e.g., `creamypattern.png`) live in `shared/patterns/`; shared icons live in `shared/symbols/`. `python3 build.py --verify` fails if any two binary files share an identical SHA-256 hash.
2. **Reasonable Per-Asset Size Caps:**
   - Raster images, QR artwork, and background textures (`.png`, `.jpg`, `.webp`, `.svg`): **≤ 2 MB** per file (optimize PNGs/WebPs before adding).
   - Font binaries (`.ttf`, `.otf`): **≤ 10 MB** per file; prefer compact variable fonts (`*_wght.ttf`) over multi-file static packs.
   - Heavy layered design sources (`.xcf`, `.kra`, `.psd`) must never be committed to Git; track them through `git alp` (`Asset-Ledger-Protocol`).
3. **Mandatory ALP Ledger (`design-log/**/*.log`):**
   Every binary asset must have a matching plain-text ALP ledger under `design-log/` recording `TARGET_RAW_PATH`, `TARGET_EXPORT_PATH`, `LAST_APPROVER`, `[VERSION: N]`, and `EXPORT_SHA256`. Both `build.py --verify` and `.github/workflows/alp-pipeline.yml` verify ledger syntax, path safety, and cryptographic SHA-256 integrity on every push and PR.
4. **Licensing & Non-Free Fonts:**
   - Every font directory in `shared/fonts/` must include its license (`OFL.txt` or `LICENSE.txt`).
   - Commercial or OS-proprietary fonts (e.g., `Segoe UI Emoji`, commercial Persian/Arabic faces) must **never** be committed. Samples originally created with proprietary fonts must substitute an open font from `shared/fonts/` for CI reproducibility and document the optional proprietary swap in their `README.md`.
5. **No Generated Artifacts in Git:**
   Never commit `.pdf`, `.tuc`, TeX `.log` files (only `design-log/**/*.log` is allowed), editor backups (`*~`, `#*#`), or `.zip` archives. Compiled PDFs and preview PNGs are generated cleanly by CI and attached to GitHub Releases with `checksums.txt`.

## 3. Working with `git-alp`

Install `git-alp` from [seyalco/Asset-Ledger-Protocol](https://github.com/seyalco/Asset-Ledger-Protocol):

```bash
curl -fsSL https://github.com/seyalco/Asset-Ledger-Protocol/releases/latest/download/install.sh | bash
```

Project configuration lives in [.alpconfig](.alpconfig) (no credentials). Whenever you add or update an image or font, update its ledger in `design-log/` and verify locally:

```bash
python3 build.py --verify
```
