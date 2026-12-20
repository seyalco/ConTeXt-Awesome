# Interactive Fillable PDF Student Registration Form (AcroForm)

| Field | Value |
| :--- | :--- |
| **Category** | Documents & Forms |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `interactive-pdf-forms`, `acroform-fields`, `natural-tables`, `printable-checkboxes` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `student-registration-form.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/student-registration-form.pdf) (also in `pdfs.zip`) |

## Overview

Creates a real, interactive, fillable & printable AcroForm PDF registration sheet purely in ConTeXt — complete with styled text fields, right-aligned numeric grade boxes, and interactive checkboxes aligned cleanly inside natural `TABLE` grids.

## Key ConTeXt Tricks

### 1. Reusable Styled PDF Form Field Presets (`\setupfield` + `\definefield`)
```tex
\setupinteraction[state=start]
\setupfield[longString][reset,horizontal][
  width=80mm, height=1.8em, frame=on, framecolor=darkblue,
  background=color, backgroundcolor=lightyellow, option=printable
]
\setupfield[numberField][reset,horizontal][
  width=30mm, height=1.8em, align=flushright, option=printable
]
\definefield[StudentName][line][longString][][John Doe]
\definefield[Active][check][checkField][][yes]
```

### 2. Printable Interactive Fields
Adding `option=printable` ensures form entries remain visible when the filled PDF is printed to paper.

## Build

```bash
python3 build.py --sample student-registration-form --thumbnails
```

## AI Agent Reuse Hints

- **Need a fillable PDF form (intake form, invoice, exam cover, survey)?** Always enable `\setupinteraction[state=start]`, define reusable field styles with `\setupfield`, include `option=printable`, and lay out labels/inputs with `\bTABLE ... \eTABLE`.
