# Foundational MetaPost Vector Geometry & Radial Loops

| Field | Value |
| :--- | :--- |
| **Category** | Graphics & Frames |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `metapost-geometry`, `radial-loops`, `variable-pen-size` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `metapost-graphics.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/metapost-graphics.pdf) (also in `pdfs.zip`) |

## Overview

A compact starter reference showing MetaPost coordinate pairs, colored closed paths, variable-diameter `pencircle` vertices, and radial `for i = 30 step 30` rotational geometry embedded inline inside ConTeXt.

## Key ConTeXt Tricks

### 1. Mixing Path Geometry and Variable Vertex Markers
```metapost
\startMPcode
  pair A, B, C, D;
  A:=(0,0); B:=(1cm,0); C:=(1cm,1cm); D:=(0,1cm);
  draw A--B--C--D--cycle withcolor red;
  draw A--C; draw B--D;
  draw B withpen pencircle scaled 10bp;
\stopMPcode
```

### 2. Polar Rotation Loops (`rotated i`)
Uses `pair a; a = right*15mm; draw a for i=30 step 30 ...` to build clean symmetrical polygons/spokes in a handful of lines.

## Build

```bash
python3 build.py --sample metapost-graphics --thumbnails
```

## AI Agent Reuse Hints

- **Need clean mathematical diagrams or geometric icons without TikZ overhead?** ConTeXt executes MetaPost natively inside LuaMetaTeX with zero external subprocesses; use `\startMPcode` directly.
