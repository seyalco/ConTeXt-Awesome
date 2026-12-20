# Custom Typescript with Full Arabic/OpenType Shaping Features

| Field | Value |
| :--- | :--- |
| **Category** | Typography |
| **Language / Direction** | English (`LTR`) — OpenType Arabic/Persian feature set included |
| **Techniques** | `custom-typescript`, `opentype-shaping`, `node-mode-features` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `handwritten-note.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/handwritten-note.pdf) (also in `pdfs.zip`) |

## Overview

A minimal, 30-line typescript template demonstrating explicit OpenType `mode=node` shaping features (`init`, `medi`, `fina`, `isol`, `liga`, `dlig`, `rlig`, `clig`, `mark`, `mkmk`, `kern`, `curs`) for personal/handwritten-style notes. Configured with bundled `Lora` for portable CI builds and ready to swap to any handwritten TTF (such as `Stanberry` or Persian `Gandom`).

## Key ConTeXt Tricks

### 1. Explicit OpenType Shaping Feature Set
```tex
\definefontfeature[handnote][
  mode=node, language=dflt, script=arab,
  init=yes, medi=yes, fina=yes, isol=yes,
  liga=yes, dlig=yes, rlig=yes, clig=yes,
  mark=yes, mkmk=yes, kern=yes, curs=yes,
]
```

### 2. Minimal Three-Block Typescript Wiring
Shows the cleanest ConTeXt pattern (`\starttypescript [serif] [Name]` → `\definebodyfont` → `\definetypeface` → `\setupbodyfont`) with optical scaling (`sa 1.25`).

## Build

```bash
python3 build.py --sample handwritten-note --thumbnails
```

## AI Agent Reuse Hints

- **Need a minimal custom TTF typescript with cursive/Arabic shaping enabled?** Copy `main.ctx` and replace `file:m-Lora-VariableFont_wght.ttf` with the target font file.
