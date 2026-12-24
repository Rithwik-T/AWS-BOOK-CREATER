# AWS Book Helper

AWS Book Helper is a professional print-ready PDF interior generator and publisher suite built on ReportLab for books, planners, notebooks, and puzzles. It is available both as a Python CLI library and as a self-hostable Web Studio.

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

## 🌐 Host the Web Studio Yourself

If you want to run and host the web application yourself locally or on a server:

### Prerequisites
- Node.js (v18+)

### Steps
1. Clone the Repository:
   ```bash
   git clone https://github.com/Rithwik-T/AWS-BOOK-CREATER.git
   cd AWS-BOOK-CREATER
   ```

2. Install Node Dependencies:
   ```bash
   npm install --legacy-peer-deps
   ```

3. Run the Development Server:
   ```bash
   npm run dev
   ```
   Open `http://localhost:3000` in your browser.

4. Build for Production:
   ```bash
   npm run build
   ```

---

## 💻 Python CLI Installation & Quick Start

*Note: ReportLab requires **Python 3.10+**. Ensure your environment is running Python 3.10 or higher.*

### 1. Set Up Virtual Environment (Python 3.10+)
```bash
python3.10 -m venv .venv
source .venv/bin/activate
```

### 2. Install in Editable Mode
```bash
pip install --upgrade pip
pip install -e .
```

---

## Running Tests
Run the pytest test suite:
```bash
pip install -e ".[dev]"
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

---

## License
This project is open-source software released under the [MIT License](LICENSE).
