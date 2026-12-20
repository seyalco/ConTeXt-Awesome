# Stepped Geometric Corner Frame in MetaPost

| Field | Value |
| :--- | :--- |
| **Category** | Graphics & Frames |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `metapost-paths`, `geometric-ornaments`, `custom-frames` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `ornaments.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/ornaments.pdf) (also in `pdfs.zip`) |

## Overview

Shows how to assemble custom architectural/stepped borders by defining each edge (`LeftFrame`, `TopFrame`, `RightFrame`, `BottomFrame`) as a separate named MetaPost `path` and joining them into a single closed `cycle`.

## Key ConTeXt Tricks

### 1. Modular Four-Side Path Composition
```metapost
path TopFrame, BottomFrame, RightFrame, LeftFrame, MyFrame;
LeftFrame   := (0,0)--(0,1cm)--(-1cm,1cm)--(-1cm,2cm)--(0,2cm)--(0,3cm);
TopFrame    := (0,3cm) -- (4cm,3cm);
RightFrame  := (4cm,3cm) -- (4cm,0);
BottomFrame := (4cm,0) -- (0,0);
MyFrame     := (LeftFrame)--(TopFrame)--(RightFrame)--(BottomFrame)--cycle;
draw MyFrame withpen pencircle scaled 2mm withcolor blue;
```

## Build

```bash
python3 build.py --sample ornaments --thumbnails
```

## AI Agent Reuse Hints

- **Want decorative notched/tabbed frames around any ConTeXt box?** Replace the fixed `4cm`/`3cm` coordinates with `OverlayWidth` and `OverlayHeight` inside `\startuseMPgraphic` and attach it via `\defineoverlay`.
