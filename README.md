# SPICE Netlist Analyzer

Welcome to the SPICE Netlist Analyzer! 

This project was built to bring the power of Python to electrical circuit analysis. It’s designed as a lightweight, modular toolkit that helps you parse, validate, and analyze SPICE netlist files—the text-based blueprints of electrical circuits.

Whether you're looking for a quick DC operating point analysis for a simple voltage divider or building out a more complex simulation engine, this project provides the solid foundation you need.

## The "Brain" and the "Faces"
Under the hood, this project is split into two parts:
1.  **The Brain (`circuitlib/`)**: A clean, type-checked Python core that handles all the heavy lifting: parsing text, mapping circuit graphs, catching design errors (like dangling nodes), and solving DC node voltages.
2.  **The Faces (`desktop/` & `web/`)**: Two friendly interfaces built on top of that brain. You can use the local PyQt desktop app for offline analysis, or the Streamlit web app for a quick, browser-based experience.

## Getting Up and Running

Since this project consists of multiple parts, we’ll set it up by installing the core dependencies.

### 1. Setup your environment
First, ensure you have Python installed, then set up a virtual environment to keep things tidy:

```bash
# Navigate to the project folder
cd ~/circuit-tools

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies
Because the project structure is modular, we install the core dependencies directly:

```bash
pip install numpy networkx scipy matplotlib fastapi uvicorn streamlit PyQt6 pytest mypy
```

### 3. Running the Tools

Make sure to set your Python path so the apps can find the `circuitlib` core:
```bash
export PYTHONPATH=$(pwd)
```

**Desktop App:**
```bash
python3 desktop/main.py
```

**Web App:**
*In one terminal tab (Backend):*
```bash
uvicorn web.backend.main:app --reload
```
*In a second terminal tab (Frontend):*
```bash
streamlit run web/frontend/app.py
```

## Testing
We take reliability seriously. You can verify the engine is working perfectly by running our test suite:

```bash
PYTHONPATH=. pytest circuitlib/tests/test_parser.py
```

---
*Built with passion for electrical engineering and clean Python code.*
