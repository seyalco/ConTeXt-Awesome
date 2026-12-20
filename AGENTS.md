# AGENTS.md — AI Agent Guide to `ConTeXt-Awesome`

This repository is a curated, reproducible library of **ConTeXt LMTX** typesetting recipes, MetaPost graphics, interactive PDF forms, bilingual RTL/LTR setups, and full publication templates.

## Fast Discovery (Start Here)

1. **Read `catalog.json` first.** Every sample and template is indexed with:
   - `id`, `title`, `category`, `path`, `entrypoint` (`main.ctx`)
   - `language` (`en`, `bilingual`), `direction` (`ltr`, `rtl`)
   - `techniques` — searchable tags such as:
     - `color-emoji` — Twemoji Mozilla COLR/CPAL fallback (`shared/fonts/FallbackFonts.ctx`, `templates/principle-manifesto`, `templates/farnam-editorial`, `samples/documents-and-forms/bullet-journal-interactive`)
     - `ai-qr-code` — embedding AI-generated artistic QR codes harmoniously in editorial PDFs (`templates/farnam-editorial`)
     - `lua-variable-font-matrix` — Lua-generated 48-slot weight × size variable font bodyfont definitions (`templates/farnam-editorial/Setups/Fonts.ctx`)
     - `per-page-layout` / `multikind-paragraphs` — changing MetaPost frame/background styling dynamically across page breaks (`samples/typography/per-page-typography`)
     - `font-goodies-lfg` / `colored-diacritics` — Lua `.lfg` colorschemes for Arabic/Persian vowel marks (`samples/typography/font-goodies-diacritics`, `templates/farnam-editorial/myfontgoodies.lfg`)
     - `multipage-callout` — MetaPost-bordered heading + multi-page breaking `textbackground` (`samples/graphics-and-frames/multipage-funny-frame`)
     - `lmt-svg` / `withpattern` / `png-pattern-background` — tiled textures and native LMTX SVG decorations (`samples/graphics-and-frames/pattern-framed`, `samples/graphics-and-frames/png-pattern-background`)
     - `svg-symbols` / `baseline-kerning` — custom optically-kerned SVG icon bullets (`samples/lists-and-environments/kerned-icon-itemize`)
     - `interactive-pdf-forms` / `acroform-fields` — fillable PDF inputs & checkboxes (`samples/documents-and-forms/student-registration-form`, `samples/documents-and-forms/bullet-journal-interactive`)
     - `inline-footnotes` — inline note markers with vertical baseline offset (`samples/typography/inline-footnotes`)
     - `exam-layout` — two-column nested multiple-choice & True/False exam sheets (`samples/documents-and-forms/biology-exam`, `samples/documents-and-forms/english-exam`)
     - `lmt-shade-gradient` / `book-cover` — linear MetaFun gradient banners & letterspaced covers (`samples/documents-and-forms/legrand-orange-book`, `templates/farnam-editorial`)
2. **Read the sample's `README.md`** for annotated ConTeXt snippets and an `## AI Agent Reuse Hints` section telling you exactly which setup blocks to copy.
3. **For full multilingual EN/FA book starter infrastructure**, also see the companion repo [`seyalco/ConTeXt-AdvancedKit`](https://github.com/seyalco/ConTeXt-AdvancedKit) and [`seyalco/ConTeXt-Studio`](https://github.com/seyalco/ConTeXt-Studio).

## Shared Portable Infrastructure (`shared/`)

- `shared/SearchPaths.ctx` — auto-discovers the repository root (`build.py`) and wires `\usepath` + `\setupexternalfigures[directory={...}]` for both local `Setups/`/`Sections/`/`assets/` and `shared/**`.
- `shared/fonts/FontsLoader.ctx` — adds `shared/fonts/**` to `OSFONTDIR` at runtime so ConTeXt finds bundled open fonts without host font installation.
- `shared/fonts/FallbackFonts.ctx` — ready-to-use `Twemoji.Mozilla.ttf` color emoji fallback (`\setups[fallbackfonts]`).
- `shared/symbols/` — colored/uncolored SVG symbols + Python symbol-map generators (`SymbolMap.ctx`).

## Commands

```bash
python3 build.py --list                        # List all cataloged entries
python3 build.py --verify                      # Validate catalog, READMEs, ALP ledgers & dedup rules
python3 build.py --sample farnam-editorial     # Compile one sample cleanly into outputs/
python3 build.py --all --thumbnails            # Compile all samples + page-1 PNG previews
python3 -m unittest discover -s tests -v       # Run repository unit tests
```

## Hard Guardrails

- **Never commit** `.pdf`, `.tuc`, TeX `.log` (outside `design-log/`), or duplicate binaries.
- **Keep binary assets ALP-compliant** (see `ASSETS.md`): every font/image/SVG must have a unique SHA-256 and a matching ledger under `design-log/**/*.log`.
- **Verify builds** using `python3 build.py --sample <slug>` (which checks `%PDF-` magic bytes and scans `compile.log` for TeX/LuaTeX errors).
