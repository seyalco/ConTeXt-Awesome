# Screen-First B5 E-Book with Color Emoji & Custom Heads

| Field | Value |
| :--- | :--- |
| **Category** | Documents & Forms |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `ebook-b5-layout`, `color-emoji`, `pt-sans-typescript`, `custom-headings` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `simplegreen-ebook.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/simplegreen-ebook.pdf) (also in `pdfs.zip`) |

## Overview

The culmination of the `simplegreen` v1 → v4 design series: an 8-page B5 screen-reading e-book combining `PT Sans` body text, `Twemoji.Mozilla.ttf` color emoji fallback, custom display heads (`\definehead[myhead][subject]`, `\definehead[yourhead][subject]`), and generous screen margins.

## Key ConTeXt Tricks

### 1. Portable Color Emoji + Sans Body Pairing
Replaces Windows-only `seguiemj.ttf` from the early prototype with bundled `Twemoji.Mozilla.ttf` (`colr=yes, svg=yes, sbix=yes`) attached to `PT Sans` via `[fallbacks=myfallback]`.

### 2. Custom Unnumbered Subject Heads (`\definehead`)
Defines paired heading levels (`myhead` with accent font `Montserrat-SemiBold.ttf` — originally `DancingScript-Bold` — and subtle secondary `yourhead`) with tight vertical rhythm (`before={\blank[2mm]}`, `after={\blank[none]}`).

## Build

```bash
python3 build.py --sample simplegreen-ebook --thumbnails
```

## AI Agent Reuse Hints

- **Designing a tablet/screen-first B5 e-book?** Copy the B5 `\setuplayout` geometry and paired `\definehead[...][subject]` definitions from `main.ctx`.
