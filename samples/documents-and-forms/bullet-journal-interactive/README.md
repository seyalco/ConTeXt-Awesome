# Interactive PDF Habit Tracker & Bullet Journal

| Field | Value |
| :--- | :--- |
| **Category** | Documents & Forms |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `interactive-pdf-forms`, `bullet-journal`, `color-emoji`, `framed-cards`, `planner-layout` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `bullet-journal-interactive.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/bullet-journal-interactive.pdf) (also in `pdfs.zip`) |

## Overview

Combines ConTeXt's interactive AcroForm fields (`\definefield`) with color emoji headings (`🎯` via `Twemoji.Mozilla.ttf`), warm cream `framedtext` cards, and clean daily habit tables to produce a digital-first fillable bullet journal page.

## Key ConTeXt Tricks

### 1. Interactive Planner Cards with Color Emoji & Fillable Boxes
```tex
\startframedtext[width=broad, frame=on, framecolor=bulletblue,
                 background=color, backgroundcolor=lightcream]
  {\tfb\bf Daily Habits}
  \bTABLE[frame=off, width=fit, offset=3mm]
    \bTR \bTD \field[Habit1] \eTD \bTD Morning Exercise \eTD \eTR
  \eTABLE
\stopframedtext
```

## Build

```bash
python3 build.py --sample bullet-journal-interactive --thumbnails
```

## AI Agent Reuse Hints

- **Building fillable planners, habit trackers, or printable workbooks?** Combine `shared/fonts/FallbackFonts.ctx` (for crisp color emoji headers) with `\setupfield` + `\startframedtext` cards.
