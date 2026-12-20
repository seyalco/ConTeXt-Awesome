# Multi-Column Exam Paper with Dual MetaPost Footer Rules

| Field | Value |
| :--- | :--- |
| **Category** | Documents & Forms |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `exam-layout`, `nested-itemgroups`, `two-column-choices`, `metapost-footer-rules` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `biology-exam.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/biology-exam.pdf) (also in `pdfs.zip`) |

## Overview

A real Grade-8 Biology model examination layout demonstrating nested numbered questions with two-column lettered answer choices (`A–D`), structured institutional exam headers, and stacked dual-color MetaPost rules anchored to the page footer.

## Key ConTeXt Tricks

### 1. Nested Multi-Column Multiple-Choice Questions (`setups.tex`)
```tex
\defineitemgroup[Question]
\setupitemgroup[Question][1][n, 2*broad]
\setupitemgroup[Question][2][A, joinedup]
\setupitemgroup[Question][1][inbetween={\blank[0.5cm]}]
```
Inside `main.ctx`, short answer choices switch seamlessly to two columns via `\startitemgroup[Question][columns,two]`, while long choices stay single-column automatically.

### 2. Stacked Dual-Color MetaPost Footer Overlays
Two `\startuniqueMPgraphic` overlays (`backfore` in red, `bakfore` in blue) are layered on `[footer][text]` via `background={backfore,bakfore}`.

## Build

```bash
python3 build.py --sample biology-exam --thumbnails
```

## AI Agent Reuse Hints

- **Generating multiple-choice exams or quizzes?** Copy `setups.tex` — level-1 `Question` handles numbering while level-2 `[columns,two]` formats compact `A/B/C/D` options cleanly.
