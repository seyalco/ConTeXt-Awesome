# Custom Vector SVG Icon Bullets with Optical Baseline Kerning

| Field | Value |
| :--- | :--- |
| **Category** | Lists & Environments |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `custom-itemize`, `svg-symbols`, `baseline-kerning`, `glyph-scaling`, `two-column-lists` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `kerned-icon-itemize.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/kerned-icon-itemize.pdf) (also in `pdfs.zip`) |

## Overview

Demonstrates how to turn external SVG icons (`assets/smile.svg`, `assets/sparkles.svg`) into custom ConTeXt `\definesymbol` bullets inside a two-column itemize group, fine-tuning their vertical optical alignment (`\lower 0.2ex`), horizontal/vertical glyph scaling (`\glyphxscale`, `\glyphyscale`), and inspecting exact alignment with `\showstruts` and `\showglyphs`.

## Key ConTeXt Tricks

### 1. Defining Optically-Aligned SVG Symbols for Itemize
```tex
\definesymbol[smile][{\scale[width=.5em]{\externalfigure[smile.svg]}}]
\definesymbol[sparkles][{\scale[width=.7em]{\externalfigure[sparkles.svg]}}]
\def\Gl{\lower 0.2ex\hbox{\symbol[smile]}}

\defineitemgroup[itemizeone]
\setupitemgroup[itemizeone][columns,two]
\setupitemgroup[itemizeone][color=blue, inbetween={\blank[2mm]}, symbol=smile]
```

### 2. Micro-Typography Debugging Aids
Page 2 turns on `\showstruts` and `\showglyphs` alongside `\glyphxscale` / `\glyphyscale` tests so you can visually verify icon baseline alignment down to sub-point precision.

## Build

```bash
python3 build.py --sample kerned-icon-itemize --thumbnails
```

## AI Agent Reuse Hints

- **Custom SVG bullet icons sitting slightly too high on the baseline?** Wrap the symbol in `\lower 0.2ex\hbox{\symbol[...]}` and scale relative to `em` (`width=.6em`) so icons scale proportionally with font size.
