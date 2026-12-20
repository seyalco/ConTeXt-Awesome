# Principle Long-Form Manifesto & Emoji Template

| Field | Value |
| :--- | :--- |
| **Category** | Full Publication Template |
| **Language / Direction** | English (`LTR`) — bilingual/RTL-ready architecture |
| **Techniques** | `color-emoji`, `svg-symbol-map`, `paper-texture-background`, `variable-serif`, `modular-sections`, `theme-colors`, `double-sided-layout` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `principle-manifesto.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/principle-manifesto.pdf) (also in `pdfs.zip`) |

## Overview

`principle-manifesto` is a 13-page editorial publication ("Built to Last, Designed to Matter") arguing why independent PDF documents remain uniquely valuable. Architecturally, it demonstrates a clean separation between **theme colors** (`Setups/Theme.ctx`), **page geometry & paper background** (`Setups/MasterLayout.ctx`), **fonts & emoji fallback** (`Setups/Fonts.ctx`), and **modular chapter files** (`Sections/`).

## Key ConTeXt Tricks

### 1. Color Emoji Fallback + Colored SVG Symbol Maps
Two complementary visual-icon strategies coexist cleanly:
- **Inline Unicode Color Emoji**: `shared/fonts/FallbackFonts.ctx` wires `Twemoji.Mozilla.ttf` across `0x2000-0x2BFF`, `0x2600-0x27BF`, and `0x1F000-0x1FAFF` with `rscale=0.85` so emoji match editorial serif x-height (`Lora`).
- **Named Vector Symbols**: `shared/symbols/SymbolMap.ctx` maps custom SVG assets from `shared/symbols/colored_symbols/` to reusable TeX macros when you need brand-specific vector artwork beyond Unicode emoji.

### 2. Full-Page Paper Texture Overlay (`Setups/MasterLayout.ctx`)
Applies a subtle full-bleed background texture (`assets/paper-texture.png`) across every page using a repeating page overlay:

```tex
\defineoverlay[DocBack]
  [\externalfigure[paper-texture.png][width=\paperwidth,height=\paperheight]]
\setupbackgrounds[page][background=DocBack]
```

### 3. Variable Editorial Serif Weights (`Setups/Fonts.ctx`)
Maps `m-Lora-VariableFont_wght.ttf` to `Regular` (`400`), `Medium` (`500`), `SemiBold` (`600`), and `Bold` (`700`) via OpenType `axis={wght=...}` font features while keeping all emoji fallbacks active on the typeface. *(Note: the original draft used `AncizarSerif-*.ttf`; swapped to bundled open-source `Lora` for 100% reproducible CI builds.)*

## Build

```bash
python3 build.py --sample principle-manifesto --thumbnails
```

## AI Agent Reuse Hints

- **Need inline color emoji in a serif book?** Copy `shared/fonts/FallbackFonts.ctx` and pass `[fallbacks=myfallback]` to `\definetypeface`.
- **Need a full-page paper texture?** Copy the `\defineoverlay[DocBack]` + `\setupbackgrounds[page]` pattern from `Setups/MasterLayout.ctx`.
- **Need clean multi-chapter separation?** Reuse the `main.ctx` → `Setups/` → `Sections/` module skeleton directly.
