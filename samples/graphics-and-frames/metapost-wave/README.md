# Parametric MetaPost Bézier Wave Divider

| Field | Value |
| :--- | :--- |
| **Category** | Graphics & Frames |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `metapost-curves`, `bezier-controls`, `decorative-dividers` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `metapost-wave.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/metapost-wave.pdf) (also in `pdfs.zip`) |

## Overview

A 26-line MetaPost snippet that draws a smooth repeating sinusoidal-style wave divider using cubic Bézier control points inside a horizontal shift loop.

## Key ConTeXt Tricks

### 1. Repeating Cubic Bézier Segments with `controls` and `shifted`
```metapost
\startMPcode
  pair Astart, Aend;
  Astart = (0, 5); Aend = (40, 5);
  for i = 0 upto 5:
    draw (Astart
      .. controls (5, 10) and (15, 0) .. (20, 5)
      .. controls (25, 10) and (35, 0) .. Aend) shifted (2cm*i, 0);
  endfor;
\stopMPcode
```

## Build

```bash
python3 build.py --sample metapost-wave --thumbnails
```

## AI Agent Reuse Hints

- **Need lightweight vector section dividers without external SVG/PNG files?** Wrap this `\startMPcode` block inside a `\define\WaveDivider{...}` macro and adjust the loop count (`0 upto 5`) or stroke color to match your text width.
