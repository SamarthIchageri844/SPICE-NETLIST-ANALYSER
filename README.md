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

This project acts as an "electrical interpreter." It takes raw text netlists and breathes life into them by calculating voltages, validating connections, and visualizing circuit topologies.

## 🧠 The "Brain" and the "Faces"
*   **The Brain (`circuitlib/`)**: A clean, type-checked Python engine. It handles all the heavy lifting: parsing, graphing, error catching, and DC nodal analysis.
*   **The Faces (`desktop/` & `web/`)**: Two friendly interfaces powered by the same engine. Use the **PyQt6 Desktop App** for deep-dive local analysis or the **Streamlit Web App** for quick browser-based simulation.

---

## 🚀 Getting Started

### 1. The Setup
```bash
cd ~/circuit-tools
python3 -m venv venv
source venv/bin/activate
pip install numpy networkx scipy matplotlib fastapi uvicorn streamlit PyQt6 pytest mypy
```

### 2. Launching
*Remember to export your path:* `export PYTHONPATH=$(pwd)`

*   **Desktop App:** 🖥️ 
    `python3 desktop/main.py`
*   **Web App:** 🌐 
    *   Backend: `uvicorn web.backend.main:app --reload`
    *   Frontend: `streamlit run web/frontend/app.py`

---

## 🧪 Testing the Engine
We take engineering reliability seriously. Run the test suite to verify your engine:

```bash
PYTHONPATH=. pytest circuitlib/tests/test_parser.py
```

---
*Built with ⚡, ☕, and clean Python code.*
