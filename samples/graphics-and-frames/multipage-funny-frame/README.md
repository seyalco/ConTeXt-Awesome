# Multi-Page Breaking MetaPost Callout Frame

| Field | Value |
| :--- | :--- |
| **Category** | Graphics & Frames |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `multipage-callout`, `metapost-borders`, `table-overlay`, `textbackground`, `custom-environment` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `multipage-funny-frame.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/multipage-funny-frame.pdf) (also in `pdfs.zip`) |

## Overview

Solves a classic TeX layout headache: creating a custom titled callout environment (`\startmymacro{Heading} ... \stopmymacro`) whose decorative side and bottom borders split smoothly across page boundaries without trapping content inside an unbreakable box.

## Key ConTeXt Tricks

### 1. Stitching a Heading `TABLE` Overlay to a Multi-Page `textbackground`
- **Heading accent (`table:leftframe`)**: draws a green vertical bar aligned with `tablediff := -1.8pt` so the heading line meets the body border with sub-point precision.
- **Body borders (`mpos:region:framedtext`)**: loops `for i = 1 upto nofmultipars` drawing `leftboundary`, `rightboundary`, and `bottomboundary` around every page fragment automatically:

```metapost
\startuseMPgraphic{mpos:region:framedtext}
  for i = 1 upto nofmultipars:
    draw leftboundary multipars[i] shifted (-2pt, 0) withpen pencircle scaled 2pt withcolor (0, 0.6, 0);
    draw rightboundary multipars[i] shifted (2pt, 0) withpen pencircle scaled 2pt withcolor (0, 0.6, 0);
    draw bottomboundary multipars[i] withpen pencircle scaled 2pt withcolor (0, 0.4, 0.8);
  endfor;
\stopuseMPgraphic
```

## Build

```bash
python3 build.py --sample multipage-funny-frame --thumbnails
```

## AI Agent Reuse Hints

- **Never use `\framed` for long multi-page callout boxes!** Copy `table:leftframe` + `mpos:region:framedtext` + `\startmymacro` from `main.ctx` whenever a titled note, theorem, or warning box might cross a page break.
