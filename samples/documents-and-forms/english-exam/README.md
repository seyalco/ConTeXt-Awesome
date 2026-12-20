# True/False Exam Layout with Right-Aligned Inline Choice Macro

| Field | Value |
| :--- | :--- |
| **Category** | Documents & Forms |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `exam-layout`, `inline-choice-macro`, `custom-itemize` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `english-exam.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/english-exam.pdf) (also in `pdfs.zip`) |

## Overview

A concise classroom exam sheet demonstrating how a one-line inline macro (`\tfchoice`) flushes `a) True  b) False` options neatly to the right margin on every numbered item inside a custom-colored `trufal` item group.

## Key ConTeXt Tricks

### 1. Reusable Right-Aligned Choice Macro
```tex
\definecolor[untitle][h=F51A32]
\defineitemgroup[trufal]
\define\tfchoice{ \hfill {\it a)~True \ b)~False}}
\setupitemgroup[trufal][1][n][margin=1em, color=untitle]
```

## Build

```bash
python3 build.py --sample english-exam --thumbnails
```

## AI Agent Reuse Hints

- **Need clean right-aligned score/option columns on quiz items?** Use `\hfill` inside a tiny `\define` macro appended to each `\item`.
