# Compact A7 Landscape Card with Two-Column Item Group

| Field | Value |
| :--- | :--- |
| **Category** | Lists & Environments |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `custom-itemize`, `two-column-lists`, `a7-landscape-card` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `two-column-itemize.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/two-column-itemize.pdf) (also in `pdfs.zip`) |

## Overview

A clean minimal recipe configuring a pocket-sized `A7, landscape` layout with `2mm` margins and a custom blue two-column `itemizeone` item group.

## Key ConTeXt Tricks

### 1. Custom Multi-Column Item Group Definition
```tex
\setuppapersize[A7,landscape]
\defineitemgroup[itemizeone]
\setupitemgroup[itemizeone][columns,two]
\setupitemgroup[itemizeone][color=blue, inbetween={\blank[2mm]}]
```

## Build

```bash
python3 build.py --sample two-column-itemize --thumbnails
```

## AI Agent Reuse Hints

- **Building flashcards, pocket checklists, or compact reference cards?** Copy the `A7,landscape` `\setuplayout` geometry and `[columns,two]` item group setup directly.
