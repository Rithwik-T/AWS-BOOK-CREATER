# AWS Book Helper

AWS Book Helper is a professional print-ready PDF interior generator and publisher suite built on ReportLab for books, planners, notebooks, and puzzles.

## Features
- **Print Geometry & Bleed Engine:** Trim size presets (`5x8`, `6x9`, `8x10`, `8.5x11`), automatic bleed support (`0.125"`), and dynamic gutter calculation based on total page count.
- **Modular Templates:**
  - `lined`: Ruled notebook pages with configurable line spacing.
  - `dotted`: Precision 5mm dot-grid pages clipped to safe margins.
  - `diary`: Structured daily/office planner with priorities and hourly schedule (8 AM–6 PM).
  - `wordsearch`: Working word search puzzle generator with randomized word banks and answer keys.
- **Robust CLI & Config Loader:** YAML and JSON configuration loading.
- **Publisher Web Studio:** Interactive web interface with live preview and one-click PDF generation and download.

---

## Getting Started

### 1. Clone from GitHub
```bash
git clone https://github.com/your-username/aws-book-helper.git
cd aws-book-helper
```

### 2. Pull Latest Changes
```bash
git pull origin main
```

### 3. Set Up Local Python Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev]"
```

---

## Running Tests
Run the pytest test suite to verify geometry, templates, and CLI commands:
```bash
pytest
```

---

## CLI Usage

List available templates:
```bash
awsbookhelper list-templates
```

List available trim sizes:
```bash
awsbookhelper list-sizes
```

Build a print-ready PDF interior:
```bash
awsbookhelper build --template lined --size 6x9 --pages 120 --bleed --title "My Notebook" -o output.pdf
```

Build from a configuration file (`book.yaml`):
```bash
awsbookhelper build --config book.yaml
```

---

## License
This project is open-source software released under the [MIT License](LICENSE).
