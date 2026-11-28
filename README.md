# ⚡ SPICE Netlist Analyzer

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Framework-green.svg)](https://fastapi.tiangolo.com/)
[![PyQt6](https://img.shields.io/badge/GUI-PyQt6-red.svg)](https://www.riverbankcomputing.com/software/pyqt/)

A comprehensive toolkit for parsing, validating, and analyzing SPICE electrical circuit netlists.

---

### 📡 The Circuit Architecture
```text
      [ Voltage Source ]          [ Resistor ]
           (V1)                      (R1)
      +----[ 10V ]----+------------+---[ 1kΩ ]---+
      |               |            |            |
     [0]            (Node 1)     (Node 2)      [0]
      |               |            |            |
      +---------------+------------+---[ 1kΩ ]---+
                                    [ Resistor ]
                                       (R2)
```

## 🚀 Features
- **Robust Parsing**: Converts standard .cir and .spice text files into structured data.
- **Circuit Validation**: Automatically detects common errors like dangling nodes or missing grounds.
- **DC Analysis**: Calculates nodal voltages using Modified Nodal Analysis (MNA).
- **Dual Interface**:
    - 🖥️ **Desktop App**: A dedicated PyQt6 GUI for local, offline file analysis.
    - 🌐 **Web App**: A modern FastAPI/Streamlit interface for browser-based simulation.
- **Type-Safe**: Fully type-hinted and verified with `mypy` for reliability.

---

## 🛠️ Getting Started

### 1. Setup
```bash
cd ~/circuit-tools
python3 -m venv venv
source venv/bin/activate
pip install numpy networkx scipy matplotlib fastapi uvicorn streamlit PyQt6 pytest mypy
```

### 2. Launching
*Remember to export your path:* `export PYTHONPATH=$(pwd)`

*   **Desktop App:** `python3 desktop/main.py`
*   **Web App:** 
    *   Backend: `uvicorn web.backend.main:app --reload`
    *   Frontend: `streamlit run web/frontend/app.py`

---

## 🧪 Testing
We take engineering reliability seriously. Run the test suite to verify your engine:

```bash
PYTHONPATH=. pytest circuitlib/tests/test_parser.py
```

## 🤝 Contributing
Contributions are welcome! Whether it's adding support for new SPICE components (like BJTs or MOSFETs) or improving the UI, feel free to open a Pull Request.

## 📄 License
This project is open-source and available under the **MIT License**.

---
*Built with ⚡, ☕, and clean Python code.*
