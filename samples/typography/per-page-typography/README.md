# Dynamic Per-Page & Multi-Paragraph Styling with MetaPost

| Field | Value |
| :--- | :--- |
| **Category** | Typography & Layout |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `per-page-layout`, `multikind-paragraphs`, `textbackground`, `metapost-multipars`, `page-break-styling` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `per-page-typography.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/per-page-typography.pdf) (also in `pdfs.zip`) |

## Overview

Demonstrates how ConTeXt + MetaFun (`mpos:par:color`) detects whether a paragraph block sits on a single page or spans across multiple pages and dynamically changes its visual treatment (`"single"`, `"first"`, `"middle"`, `"last"`) on each page without manual page-break markup.

## Key ConTeXt Tricks

### 1. Branching on `multikind[i]` Inside `\startuseMPgraphic`
When a `\definetextbackground` flows across pages, ConTeXt populates `nofmultipars`, `multipars[i]` (bounding paths), and `multikind[i]` (`"single"`, `"first"`, `"middle"`, `"last"`):

```metapost
\startuseMPgraphic{mpos:par:color}
  for i = 1 upto nofmultipars:
    if multikind[i] = "single":
      % Standalone frame with corner ornaments
    elseif multikind[i] = "first":
      path p;
      p := multipars[1] topenlarged 40pt bottomenlarged 10pt cornered 10mm;
      fill p withcolor 0.95white; draw p withcolor black;
    elseif multikind[i] = "middle":
      fill multipars[i] withcolor green;
      label.bot("MetaFun", origin);
    elseif multikind[i] = "last":
      fill multipars[i] withcolor blue;
    fi;
  endfor;
\stopuseMPgraphic
```

### 2. Zero-Boilerplate Usage via `\definetextbackground`
Binding `mp={mpos:par:color}` turns the MetaPost state machine into a single `\startframedbackground ... \stopframedbackground` environment that automatically adapts as prose flows across pages.

## Build

```bash
python3 build.py --sample per-page-typography --thumbnails
```

## AI Agent Reuse Hints

- **Need different styling on opening, continuation, and closing pages of a long callout/sidebar?** Copy the `for i = 1 upto nofmultipars` + `multikind[i]` switch from `main.ctx` and replace the fills/borders with your brand palette.
