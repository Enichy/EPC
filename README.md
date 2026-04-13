# Eni's Palette Creator

Create beautiful editorial color palette boards from your own color sets.

This project turns a JSON palette into a high-quality image with:
- section headers
- color swatches
- names and descriptions
- RGB badges
- light/editorial themes

---

## Features

- Non-CLI app workflow (`src/app.py`)
- JSON validation with clear error messages (`src/parsing.py`)
- Dynamic text layout and truncation (`src/typography.py`)
- Structured rendering engine (`src/renderer.py`)
- Theme token system (`src/themes.py`)
- Configurable render settings (`src/settings.py`)

---

## Requirements

- Python 3.10+
- Pillow

Install dependency:

```bash
pip install pillow
```

---

## Quick Start

Generate from the default configuration:

```bash
python main.py
```

By default, the app uses:
- input: `palette.json`
- output: `palette.png`
- theme: `editorial`

You can change those defaults in `src/settings.py` (`DEFAULT_INPUT_FILE`, `DEFAULT_OUTPUT_FILE`, `DEFAULT_THEME`).

---

## Programmatic Usage (ready for Tkinter)

Use the app service directly:

```python
from src.app import generate_palette

generate_palette(
  input_file="palette.json",
  output_file="palette_gui.png",
  theme="editorial",  # or "light"
)
```

---

## JSON Format

Top-level object must contain a non-empty `sections` array.

### Minimal example

```json
{
  "sections": [
    {
      "name": "Primary",
      "colors": ["#112233", "12,34,56"]
    }
  ]
}
```

### Full example

```json
{
  "sections": [
    {
      "name": "Couleurs principales (L'assise)",
      "colors": [
        {
          "value": "#2C251F",
          "name": "Ombre de Racine",
          "description": "Brun cendré anthracite remplaçant le noir."
        },
        {
          "value": "#D8CDB8",
          "name": "Brume d'Altitude",
          "description": "Lumière poussiéreuse remplaçant l'ivoire."
        }
      ]
    }
  ]
}
```

### Accepted color formats

- Hex: `#A1B2C3` or `A1B2C3`
- RGB: `161,178,195`

---

## Themes

- `editorial` (default): dark premium style with gold accent
- `light`: clean bright style

Example:

```bash
python main.py
```

To switch theme, set `DEFAULT_THEME = "light"` in `src/settings.py`.

---

## Project Structure

```text
PaletteCreator/
├─ main.py
├─ palette.json
├─ README.md
└─ src/
   ├─ __init__.py
  ├─ app.py
   ├─ exceptions.py
   ├─ io.py
   ├─ layout.py
   ├─ models.py
   ├─ parsing.py
   ├─ renderer.py
   ├─ rendering.py
   ├─ settings.py
   ├─ text.py
   ├─ themes.py
   └─ typography.py
```

---

## Troubleshooting

### `ModuleNotFoundError` for `PIL`
Install Pillow:

```bash
pip install pillow
```

### JSON parsing error with BOM
The loader supports UTF-8 with BOM (`utf-8-sig`). If you still get errors, re-save your JSON as UTF-8.

### Invalid color format
Use one of:
- `#D4AF37`
- `D4AF37`
- `212,175,55`

---

## Dev Validation

Compile all modules:

```bash
python -m compileall .
```

Smoke test:

```bash
python main.py
```

---

## License & Copyright

Copyright (c) 2026 Enichy. All rights reserved.
