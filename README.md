# ConTeXt-Awesome

[![CI](https://img.shields.io/github/actions/workflow/status/seyalco/ConTeXt-Awesome/ci.yml?label=CI&style=flat-square)](https://github.com/seyalco/ConTeXt-Awesome/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/seyalco/ConTeXt-Awesome?style=flat-square&color=6366f1)](https://github.com/seyalco/ConTeXt-Awesome/releases/latest)
[![ALP Ledgers](https://img.shields.io/badge/assets-git--alp%20verified-0ea5e9?style=flat-square)](ASSETS.md)
[![License](https://img.shields.io/badge/license-MIT-22c55e?style=flat-square)](LICENSE)

> **A curated, reproducible ConTeXt LMTX cookbook, template gallery, and AI-ready typesetting knowledge base — with automated PDF releases and deduplicated `git-alp` asset ledgers.**

Every sample and template in this repository compiles cleanly on **ConTeXt LMTX (`2026.07.29+`)**, includes a source-accurate `README.md` explaining the exact ConTeXt/MetaPost/Lua tricks inside, and publishes verified compiled PDFs and page-1 preview thumbnails automatically to **[GitHub Releases](https://github.com/seyalco/ConTeXt-Awesome/releases/latest)**.

---

## Why This Repository Exists

- **For Human Typesetters & Publishers:** Browse real-world editorial templates, interactive AcroForm PDFs, exam layouts, MetaPost borders, color emoji fallbacks, AI-art QR code integration, and Lua font goodies — then download compiled PDFs in one click from Releases.
- **For AI Coding Agents:** Read [`AGENTS.md`](AGENTS.md) and [`catalog.json`](catalog.json) to search proven ConTeXt LMTX recipes by technique tag (`color-emoji`, `ai-qr-code`, `per-page-layout`, `font-goodies-lfg`, `multipage-callout`, `lmt-svg`, `interactive-pdf-forms`, etc.) without hallucinating outdated LaTeX or MkIV syntax.
- **Zero Git Bloat:** Compiled PDFs never enter Git history (published to Releases), and every shared font, texture, and SVG is deduplicated (`3.94 MB` total across 21 projects) and SHA-256 verified via **[Asset Ledger Protocol (`git-alp`)](https://github.com/seyalco/Asset-Ledger-Protocol)** (`design-log/`).

---

## Full Publication Templates (`templates/`)

| Template | Highlights & ConTeXt Tricks | Pages | Guide |
| :--- | :--- | :---: | :--- |
| **[Farnam Editorial](templates/farnam-editorial/README.md)** | **AI-generated artistic QR code** in PDF CTA, Lua 48-slot variable font matrix, color emoji fallback, `.lfg` baseline goodies, gradient layer cover (`lmt_shade`), creamy tiled backgrounds | 7 | [README](templates/farnam-editorial/README.md) |
| **[Principle Manifesto](templates/principle-manifesto/README.md)** | **Color emoji (`Twemoji`) + colored SVG symbol map**, full-page paper texture overlay, variable editorial serif (`Lora`), modular multi-chapter layout | 13 | [README](templates/principle-manifesto/README.md) |
| **[Payment Guide](templates/payment-guide/README.md)** | Declarative `blueprint.yaml` metadata, 6-section customer onboarding handbook, `PT Sans` + color emoji fallback, modular setups | 9 | [README](templates/payment-guide/README.md) |

> Looking for a full multilingual **English LTR & Persian RTL** book starter kit with screen/print conditional builds? See the companion flagship repository: **[seyalco/ConTeXt-AdvancedKit](https://github.com/seyalco/ConTeXt-AdvancedKit)** (and **[seyalco/ConTeXt-Studio](https://github.com/seyalco/ConTeXt-Studio)**).

---

## Focused Recipes & Samples (`samples/`)

### Typography & Scripts (`samples/typography/`)
| Sample | Key Techniques | Guide |
| :--- | :--- | :--- |
| **[Per-Page Typography](samples/typography/per-page-typography/README.md)** | Dynamic per-page / multi-paragraph styling (`multikind[i]` = `single`, `first`, `middle`, `last`) in MetaFun | [README](samples/typography/per-page-typography/README.md) |
| **[Font Goodies Diacritics](samples/typography/font-goodies-diacritics/README.md)** | Lua `.lfg` `colorschemes` (`amiri.lfg`) auto-colorizing Arabic/Persian fatha, damma & kasra marks in RTL text | [README](samples/typography/font-goodies-diacritics/README.md) |
| **[Inline Footnotes](samples/typography/inline-footnotes/README.md)** | Custom interactive `location=text` note type with `\offset[y=-0.2ex]` baseline alignment & `\placenotes` | [README](samples/typography/inline-footnotes/README.md) |
| **[Handwritten Note](samples/typography/handwritten-note/README.md)** | Minimal custom typescript with full OpenType node-mode shaping features (`init`, `medi`, `fina`, `isol`, `mark`, `curs`) | [README](samples/typography/handwritten-note/README.md) |

### Graphics, MetaPost & Frames (`samples/graphics-and-frames/`)
| Sample | Key Techniques | Guide |
| :--- | :--- | :--- |
| **[Multipage Funny Frame](samples/graphics-and-frames/multipage-funny-frame/README.md)** | Multi-page breaking MetaPost callout stitching a heading `TABLE` accent to `mpos:region:framedtext` | [README](samples/graphics-and-frames/multipage-funny-frame/README.md) |
| **[Pattern Framed](samples/graphics-and-frames/pattern-framed/README.md)** | MetaPost `withpattern` tiled fill + native LMTX `lmt_svg` vector emoji border decorations | [README](samples/graphics-and-frames/pattern-framed/README.md) |
| **[PNG Pattern Background](samples/graphics-and-frames/png-pattern-background/README.md)** | Seamless repeating PNG paper textures inside borderless, bordered & rounded `framedtext` boxes | [README](samples/graphics-and-frames/png-pattern-background/README.md) |
| **[MetaPost Wave](samples/graphics-and-frames/metapost-wave/README.md)** | Repeating cubic Bézier wave dividers using explicit MetaPost control points | [README](samples/graphics-and-frames/metapost-wave/README.md) |
| **[MetaPost Graphics](samples/graphics-and-frames/metapost-graphics/README.md)** | Starter MetaPost geometry, variable `pencircle` vertices & radial rotation loops | [README](samples/graphics-and-frames/metapost-graphics/README.md) |
| **[Ornaments](samples/graphics-and-frames/ornaments/README.md)** | Modular 4-side stepped geometric corner frame composition (`--cycle`) | [README](samples/graphics-and-frames/ornaments/README.md) |

### Lists & Environments (`samples/lists-and-environments/`)
| Sample | Key Techniques | Guide |
| :--- | :--- | :--- |
| **[Kerned Icon Itemize](samples/lists-and-environments/kerned-icon-itemize/README.md)** | Scalable SVG bullet symbols (`\definesymbol`) with optical `\lower 0.2ex` alignment & `\showstruts`/`\showglyphs` | [README](samples/lists-and-environments/kerned-icon-itemize/README.md) |
| **[Two-Column Itemize](samples/lists-and-environments/two-column-itemize/README.md)** | Compact `A7, landscape` pocket-card layout with custom colored two-column item groups | [README](samples/lists-and-environments/two-column-itemize/README.md) |

### Documents, Forms & Books (`samples/documents-and-forms/`)
| Sample | Key Techniques | Guide |
| :--- | :--- | :--- |
| **[Student Registration Form](samples/documents-and-forms/student-registration-form/README.md)** | Interactive fillable & printable AcroForm PDF fields (`\setupfield`, `\definefield`) in natural `TABLE` grids | [README](samples/documents-and-forms/student-registration-form/README.md) |
| **[Interactive Bullet Journal](samples/documents-and-forms/bullet-journal-interactive/README.md)** | Fillable habit-tracker PDF combining AcroForm fields, Twemoji color emoji headings & cream framed cards | [README](samples/documents-and-forms/bullet-journal-interactive/README.md) |
| **[Legrand Orange Book](samples/documents-and-forms/legrand-orange-book/README.md)** | ConTeXt LMTX adaptation of the *Legrand Orange Book* cover with `lmt_shade` gradient & `\kerncharacters` | [README](samples/documents-and-forms/legrand-orange-book/README.md) |
| **[SimpleGreen E-Book](samples/documents-and-forms/simplegreen-ebook/README.md)** | Screen-first B5 e-book combining `PT Sans`, color emoji fallback & custom unnumbered `\definehead` styles | [README](samples/documents-and-forms/simplegreen-ebook/README.md) |
| **[Biology Exam](samples/documents-and-forms/biology-exam/README.md)** | Nested multiple-choice exam paper (`[columns,two]` choices) + dual-color MetaPost footer rules | [README](samples/documents-and-forms/biology-exam/README.md) |
| **[English Exam](samples/documents-and-forms/english-exam/README.md)** | Right-aligned True/False inline choice macro (`\tfchoice`) inside a custom-colored item group | [README](samples/documents-and-forms/english-exam/README.md) |

---

## Quick Start

### Prerequisites
- [ConTeXt LMTX](https://wiki.contextgarden.net/Installation) (`context` on `PATH`)
- Python 3.10+ (standard library only)
- Optional: `poppler-utils` (`pdfinfo`, `pdftoppm`) for page counts and PNG thumbnails

### Build Locally
```bash
git clone https://github.com/seyalco/ConTeXt-Awesome.git
cd ConTeXt-Awesome

# List all 21 cataloged samples & templates
python3 build.py --list

# Validate catalog, READMEs, SHA-256 dedup & ALP asset ledgers
python3 build.py --verify

# Compile a single sample cleanly into outputs/
python3 build.py --sample farnam-editorial --thumbnails

# Compile everything in parallel
python3 build.py --all --thumbnails
```

---

## Release Artifacts & Binary Policy

Every release on [GitHub Releases](https://github.com/seyalco/ConTeXt-Awesome/releases/latest) includes:
- Individual compiled PDFs (`*.pdf`) for direct one-click preview
- `ConTeXt-Awesome-<version>-pdfs.zip` — all 21 compiled PDFs in one archive
- `ConTeXt-Awesome-<version>-previews.zip` — rendered page-1 PNG thumbnails
- `ConTeXt-Awesome-<version>-assets.zip` — deduplicated binary fonts & artwork verified against `design-log/`
- `ConTeXt-Awesome-<version>-sources.zip` & `.tar.gz` — clean source snapshot
- `checksums.txt` — SHA-256 verification sums

See **[ASSETS.md](ASSETS.md)** for full `git-alp` asset governance rules and **[CONTRIBUTING.md](CONTRIBUTING.md)** to add your own ConTeXt recipe.

---

## Related `seyalco` Projects
- **[ConTeXt-AdvancedKit](https://github.com/seyalco/ConTeXt-AdvancedKit)** — Turnkey multilingual EN/FA ConTeXt LMTX book starter kit
- **[ConTeXt-Studio](https://github.com/seyalco/ConTeXt-Studio)** — Publishing studio, CLI & MCP server for ConTeXt LMTX
- **[Asset-Ledger-Protocol (`git-alp`)](https://github.com/seyalco/Asset-Ledger-Protocol)** — Lightweight, storage-agnostic Git asset ledgers without LFS bloat
- **[TypoGraphyzer](https://github.com/seyalco/TypoGraphyzer)** — Automated font specimen generator built on ConTeXt LMTX

📄 **License:** [MIT](LICENSE) (open-source fonts retain their respective SIL OFL / Apache-2.0 / CC-BY-4.0 licenses).
