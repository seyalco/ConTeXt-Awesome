# Legrand Orange Book Cover Adaptation in ConTeXt LMTX

| Field | Value |
| :--- | :--- |
| **Category** | Documents & Forms |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `book-cover`, `lmt-shade-gradient`, `letterspacing`, `tex-gyre-adventor` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `legrand-orange-book.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/legrand-orange-book.pdf) (also in `pdfs.zip`) |

## Overview

A clean ConTeXt LMTX adaptation of the iconic *Legrand Orange Book* cover aesthetic, pairing `TeX Gyre Adventor` (bundled with ConTeXt LMTX) with wide display letterspacing and a linear MetaFun orange gradient title band.

## Key ConTeXt Tricks

### 1. Linear MetaFun Gradient Overlay (`lmt_shade`)
```metapost
\startreusableMPgraphic{beta}
  draw lmt_shade [
    path = fullsquare xscaled OverlayWidth yscaled OverlayHeight,
    direction = "center",
    alternative = "linear",
    colors = { "pinkor", "pinko" },
  ]
\stopreusableMPgraphic
\defineoverlay[beta][\reuseMPgraphic{beta}]
```

### 2. Editorial Display Tracking & Word Spacing
Combines `\spaceskip .4em` and `\kerncharacters[0.14]` inside `\startstandardmakeup` for a modern geometric book cover without external vector graphics.

## Build

```bash
python3 build.py --sample legrand-orange-book --thumbnails
```

## AI Agent Reuse Hints

- **Need a bold gradient title banner on a cover page?** Reuse the `lmt_shade` `\startreusableMPgraphic` overlay from `setups.tex` — it scales cleanly to any `\framed` width/height.
