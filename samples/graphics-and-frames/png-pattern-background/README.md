# Repeating PNG Texture Backgrounds Inside Framed Text Boxes

| Field | Value |
| :--- | :--- |
| **Category** | Graphics & Frames |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `png-pattern-background`, `withpattern`, `framedtext-variants`, `overlays` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `png-pattern-background.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/png-pattern-background.pdf) (also in `pdfs.zip`) |

## Overview

Demonstrates how to tile a tiny `30 KB` seamless PNG texture (`shared/patterns/creamypattern.png`) smoothly across arbitrary framed boxes using MetaPost `withpattern`, showcased across three reusable `\defineframedtext` variants (borderless, bordered, and rounded corners).

## Key ConTeXt Tricks

### 1. Seamless Image Tiling Across Any `OverlayBox`
```tex
\startuseMPgraphic{PatternBackground}
  draw OverlayBox withpattern (
    btex \externalfigure[creamypattern.png][width=30mm] etex
  );
\stopuseMPgraphic
\defineoverlay[PatternBackground][\useMPgraphic{PatternBackground}]
```

### 2. Three Composable `\defineframedtext` Styles
Reuses the single `PatternBackground` overlay across `PatternFrame`, `PatternFrameBordered` (`rulethickness=2pt`), and `PatternFrameRounded` (`corner=round, radius=5mm`).

## Build

```bash
python3 build.py --sample png-pattern-background --thumbnails
```

## AI Agent Reuse Hints

- **Want rich paper/fabric card backgrounds without multi-megabyte full-page rasters?** Tile a tiny seamless PNG (`< 50 KB`) with `draw OverlayBox withpattern (btex \externalfigure[...] etex)`.
