# Pattern-Filled MetaPost Frame with LMTX SVG Emoji Border

| Field | Value |
| :--- | :--- |
| **Category** | Graphics & Frames |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `lmt-svg`, `withpattern`, `svg-decorations`, `metapost-frames` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `pattern-framed.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/pattern-framed.pdf) (also in `pdfs.zip`) |

## Overview

Combines two signature ConTeXt LMTX capabilities in one clean parametric figure: filling a MetaPost rectangle with a tiled texture (`withpattern`) and stamping native vector SVG icons (`lmt_svg`) evenly along all four edges.

## Key ConTeXt Tricks

### 1. Native LMTX Vector SVG Rendering Inside MetaPost (`lmt_svg`)
Unlike legacy TeX workflows that require converting SVGs to PDF via Inkscape, ConTeXt LMTX renders SVG paths directly inside MetaFun:

```metapost
picture emoji;
emoji := image (
  draw lmt_svg [ filename = "smiling.svg", width = emoji_width ];
);
```

### 2. Pattern-Filled Frame + Parametric Four-Side Distribution
Fills `main_rectangle` with `withpattern (btex \externalfigure[creamypattern.png] etex)` and places `num_emoji_horizontal` × `num_emoji_vertical` copies around the perimeter using centralized spacing variables.

## Build

```bash
python3 build.py --sample pattern-framed --thumbnails
```

## AI Agent Reuse Hints

- **Need vector SVG stamps inside MetaPost graphics?** Use `lmt_svg [ filename = "...", width = ... ]` — ConTeXt LMTX parses SVGs natively with zero external Inkscape dependency.
