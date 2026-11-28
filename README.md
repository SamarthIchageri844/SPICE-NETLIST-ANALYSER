# SPICE Netlist Analyzer

A comprehensive tool for parsing, validating, and analyzing SPICE electrical circuit netlists.

## Project Structure
- `circuitlib/`: Core Python library for parsing and analysis.
- `desktop/`: PyQt6 desktop application.
- `web/`: FastAPI backend and Streamlit frontend.

## Installation

```bash
# Navigate to the project directory
cd ~/circuit-tools

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install .
```

## Running the Applications

### Desktop App
```bash
python3 desktop/main.py
```

### Web App
1. Start the FastAPI backend:
   ```bash
   uvicorn web.backend.main:app --reload
   ```
2. Start the Streamlit frontend:
   ```bash
   streamlit run web/frontend/app.py
   ```

## Testing
```bash
pytest circuitlib/tests/test_parser.py
```
