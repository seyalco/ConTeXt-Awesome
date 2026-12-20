# Step-by-Step Instructional Handbook (Blueprint Template)

| Field | Value |
| :--- | :--- |
| **Category** | Full Publication Template |
| **Language / Direction** | English (`LTR`) |
| **Techniques** | `blueprint-yaml`, `color-emoji`, `modular-sections`, `pt-sans-typescript`, `theme-colors`, `instructional-handbook` |
| **Tested With** | ConTeXt LMTX `2026.07.29` |
| **Compiled PDF** | [Download `payment-guide.pdf`](https://github.com/seyalco/ConTeXt-Awesome/releases/latest/download/payment-guide.pdf) (also in `pdfs.zip`) |

## Overview

`payment-guide` is a 9-page step-by-step customer onboarding handbook explaining cryptocurrency/wallet payments across six modular sections (`1_Preamble` through `6_FAQ`). It pairs a classic `PT Sans` + `Twemoji` visual hierarchy with a machine-readable `blueprint.yaml` metadata file for template automation.

## Key ConTeXt Tricks

### 1. Declarative `blueprint.yaml` Template Metadata
Includes `blueprint.yaml` capturing template tags, target ConTeXt version, supported language/size flavors (`printed`, `mobile`, `screen`), and expected asset tree — ideal for automated document pipelines or AI agents scaffolding new handbooks.

### 2. Clean 6-Section Instructional Decomposition
`main.ctx` remains 25 lines long by delegating paths, theme, fonts, layout, and numbered sections (`1_Preamble.ctx` … `6_FAQ.ctx`) to dedicated files:

```tex
\starttext
\input{1_Preamble.ctx}
\input{2_MetaMask_Setup.ctx}
\input{3_Wallet_Address.ctx}
\input{4_Funding.ctx}
\input{5_Payment.ctx}
\input{6_FAQ.ctx}
\stoptext
```

### 3. Static Sans Family + Accent Fonts + Emoji Fallback
Combines `PTSans-{Regular,Italic,Bold,BoldItalic}.ttf` with `Twemoji.Mozilla.ttf` (for callout symbols like `❌` and `✅`) and dedicated accent font definitions (`FontHeader`, `FontFooter`, `FontImportant`).

## Build

```bash
python3 build.py --sample payment-guide --thumbnails
```

## AI Agent Reuse Hints

- **Need a customer onboarding guide or FAQ manual?** Clone `templates/payment-guide/` and replace `Sections/1_*.ctx` through `6_*.ctx` while keeping `Setups/` intact.
- **Building a template CLI?** Inspect `blueprint.yaml` for a clean manifest convention separating metadata, flavors, and assets.
