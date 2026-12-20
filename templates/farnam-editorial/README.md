# Farnam Editorial Essay & AI QR Code Template

| Field | Value |
| :--- | :--- |
| **Category** | Full Publication Template |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `ai-qr-code`, `lua-variable-font-matrix`, `color-emoji`, `font-goodies-lfg`, `png-pattern-background`, `layer-cover-page`, `lmt-shade-gradient`, `multipage-callout` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `farnam-editorial.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/farnam-editorial.pdf) (also in `pdfs.zip`) |

## Overview

`farnam-editorial` is a complete long-form editorial essay template designed for rich digital reading and print-ready essays. It combines a layered MetaFun gradient title page, warm cream paper aesthetics, Lua-generated variable-font typography, color emoji headings, and a closing call-to-action featuring an **AI-generated artistic QR code** integrated natively into the PDF layout.

## Key ConTeXt Tricks

### 1. Embedding AI-Generated Creative QR Codes in PDFs
Standard black-and-white QR blocks clash with editorial layouts. In `Sections/section1.ctx` (lines 107–136), this template pairs editorial prose with a stylized **AI-generated QR artwork** (`assets/ai-qr-fsblog.png`, generated to match the warm document palette and verified with a scanner) inside a borderless two-column natural `TABLE`:

```tex
\setupTABLE[frame=off]
\bTABLE
\bTR
  \bTD[width=0.68\textwidth, align={hyphenated,tolerant}]
    Our website, \goto{{\bf fs.blog}}[url(https://fs.blog/)], is home to
    {\bf hundreds of articles}. Scan the code below to unlock a world of knowledge.
  \eTD
  \setupcaption[figure][inbetween={\vskip-5pt}]
  \bTD[width=0.42\textwidth, align={flushright,lohi}]
    \placefigure[nonumber][fig:stepgable]
      {\tfx Scan to visit fs.blog}
      {\externalfigure[ai-qr-fsblog.png][width=3.5cm]}
  \eTD
\eTR
\eTABLE
```

**Design tip:** Keep the printed QR width at `3.2–4.0 cm`, leave a clean quiet zone around the artwork, and pair the graphic with a clickable `\goto{...}[url(...)]` link so both print readers and screen readers can open the target effortlessly.

### 2. Lua-Generated 48-Slot Variable Font Matrix (`Setups/Fonts.ctx`)
Instead of hand-writing dozens of `\definebodyfont` mappings, `Setups/Fonts.ctx` uses a short `\startluacode` loop over **8 variable weights** (`axis={wght=200}` to `900`) × **6 optical sizes** (`""`, `a`, `b`, `c`, `d`, `x`) to generate 48 switch macros (`\el`, `\lf`, `\tf`, `\md`, `\sb`, `\bf`, `\eb`, `\bl`, plus `\mdb`, `\bfd`, `\tfc`, etc.) from a single open variable font (`m-AlanSans-VariableFont_wght.ttf`):

```lua
local weights = {
  {short = "el", font = "SansExtralight"}, {short = "md", font = "SansMedium"},
  {short = "sb", font = "SansSemibold"},   {short = "bf", font = "SansBold"},
}
-- Emits \definebodyfont[default][ss][...] dynamically for every weight x size pair
```

### 3. Color Emoji in Headings & Callouts (`shared/fonts/FallbackFonts.ctx`)
`Twemoji.Mozilla.ttf` is attached via `\definefontfallback[myfallback]` with `colr=yes, svg=yes, sbix=yes`, allowing native Unicode emoji (`🚀`, `🌐`, `🧭`, `🧮`, `🧠`, `⚠`) directly inside chapter titles and prose.

### 4. Layer-Positioned Title Page with `lmt_shade` Gradient (`Setups/TitlePage.ctx`)
All cover metadata (`institution`, `majorheading`, `title`, `author`, `date`) and anchor coordinates live in `\setvariables[project]` and `\setvariables[coverpos]`, rendered onto independent `\definelayer` slots over a linear MetaFun gradient (`draw lmt_shade [...]`).

### 5. Baseline-Shift Lua Font Goodies (`myfontgoodies.lfg`)
Includes a minimal `.lfg` goodies file illustrating how to apply a vertical baseline offset (`yoffset = -0.5ex`) cleanly without hacking TeX boxes.

## Build

```bash
python3 build.py --sample farnam-editorial --thumbnails
```

All required fonts (`Alan Sans`, `Twemoji Mozilla`, `Nahid`, `Montserrat`) and `creamypattern.png` load automatically from `shared/` via `shared/SearchPaths.ctx`.

## AI Agent Reuse Hints

- **Need an AI-art QR code CTA block?** Copy the borderless 2-column `\bTABLE` + `\placefigure[nonumber]` block from `Sections/section1.ctx` lines 101–136.
- **Need all weights of a single variable TTF without boilerplate?** Copy the `\startluacode` matrix from `Setups/Fonts.ctx` and swap only the `.ttf` filename.
- **Need a configurable cover page?** Copy `Setups/TitlePage.ctx` and adjust only `\setvariables[project]` and `\setvariables[coverpos]`.
