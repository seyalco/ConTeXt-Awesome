# Custom Inline Footnotes with Baseline Offset

| Field | Value |
| :--- | :--- |
| **Category** | Typography & Layout |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `inline-footnotes`, `custom-note-type`, `baseline-offset`, `interactive-links` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `inline-footnotes.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/inline-footnotes.pdf) (also in `pdfs.zip`) |

## Overview

Shows how to create a custom interactive note stream (`Mynote`) that renders markers cleanly inside running text with optical baseline alignment (`-0.2ex`) across roman, sans-serif, and bold monospace passages, then outputs all collected notes at a chosen point with `\placenotes[Mynote]`.

## Key ConTeXt Tricks

### 1. Custom Inline Note Type + Baseline Correction
```tex
\setupinteraction[state=start]
\define[1]\MyNoteTextcommand{\offset[y=-0.2ex]{#1}}

\definenote[Mynote]
\setupnote[Mynote][
  location=text,
  textstyle=,
  textcommand=\MyNoteTextcommand,
]
```

### 2. Deferred Collection with `\placenotes`
Setting `location=text` stops notes from jumping to the page bottom and lets you place them wherever you want (e.g., end of section or end of chapter) with `\placenotes[Mynote]`.

## Build

```bash
python3 build.py --sample inline-footnotes --thumbnails
```

## AI Agent Reuse Hints

- **Need endnotes or per-section notes instead of page-bottom footnotes?** Use `\definenote` + `location=text` + `\placenotes[...]`.
- **Superscript markers look too high in a custom font?** Wrap the marker with `\define[1]\MyNoteTextcommand{\offset[y=-0.2ex]{#1}}`.
