# Colorizing Arabic/Persian Diacritics with Lua Font Goodies (`.lfg`)

| Field | Value |
| :--- | :--- |
| **Category** | Typography & RTL Scripts |
| **Language / Direction** | Bilingual (`Arabic/Persian RTL` + `English LTR`) |
| **Techniques** | `font-goodies-lfg`, `rtl-arabic-persian`, `colored-diacritics`, `colorschemes` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `font-goodies-diacritics.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/font-goodies-diacritics.pdf) (also in `pdfs.zip`) |

## Overview

Demonstrates how a tiny ConTeXt Lua font goodies file (`amiri.lfg`) assigns Unicode Arabic/Persian vowel marks (`fatha`/`fathatan`, `damma`/`dammatan`, `kasra`/`kasratan`) to numbered color categories so educational, linguistic, or Quranic texts can colorize diacritics automatically without manually wrapping every glyph.

## Key ConTeXt Tricks

### 1. Defining Unicode Color Categories in `amiri.lfg`
```lua
return {
  name = "Amiri",
  version = "1.00",
  colorschemes = {
    arabdia = {
      [1] = { 0x064E, 0x064B }, -- fatha, fathatan
      [2] = { 0x064F, 0x064C }, -- damma, dammatan
      [3] = { 0x0650, 0x064D }, -- kasra, kasratan
    }
  }
}
```

### 2. Attaching the Goodies & Palette to Any Arabic/Persian Font
```tex
\definefontfeature[arabic-colored][arabic][goodies=amiri, colorscheme=arabdia]
\definepalet[arabdia][1=darkred, 2=darkblue, 3=darkgreen]
\definefont[ArabicMain][file:m-Parastoo-VariableFont_wght.ttf*arabic-colored at 16pt]
```
Inside RTL text, activate coloring with `\setfontcolorscheme[1]`.

## Build

```bash
python3 build.py --sample font-goodies-diacritics --thumbnails
```

## AI Agent Reuse Hints

- **Need color-coded Arabic/Persian tashkeel/erab marks?** Copy `amiri.lfg`, extend the Unicode codepoints if you also need sukun (`0x0652`) or shadda (`0x0651`), and pair `goodies=amiri, colorscheme=arabdia` with `\definepalet[arabdia]` + `\setfontcolorscheme[1]`.
