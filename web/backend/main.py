from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Union
import io

# Import from our core library
from circuitlib.parser import parse_netlist
from circuitlib.validate import CircuitValidator
from circuitlib.analyze import DCSolver

app = FastAPI(
    title="SPICE Netlist Analysis API",
    description="API for parsing, validating, and analyzing SPICE netlists."
)

class AnalysisResult(BaseModel):
    title: str
    components: List[Dict[str, Union[str, float, List[str]]]]
    validation_errors: List[str]
    dc_voltages: Dict[str, float] = {}
    raw_netlist: str

@app.post("/analyze", response_model=AnalysisResult)
async def analyze_netlist(file: UploadFile = File(...)):
    """Upload a SPICE netlist file for analysis."""
    try:
        content = await file.read()
        netlist_text = content.decode("utf-8")

        # Parse netlist
        netlist = parse_netlist(netlist_text)

        # Validate circuit
        validator = CircuitValidator(netlist)
        validation_errors = validator.validate()

        # Perform DC Analysis
        dc_voltages = {}
        if not validation_errors:
            solver = DCSolver(netlist)
            solver_results = solver.solve()
            # If there's a singular matrix error, return it as a validation issue
            if "error" in solver_results:
                validation_errors.append(f"Analysis Error: {solver_results['error']}")
            else:
                dc_voltages = solver_results

        # Prepare components for JSON serialization
        components_data = [
            {
                "name": comp.name,
                "nodes": comp.nodes,
                "value": comp.value,
                "unit": comp.unit
            } for comp in netlist.components
        ]

        return AnalysisResult(
            title=netlist.title,
            components=components_data,
            validation_errors=validation_errors,
            dc_voltages=dc_voltages,
            raw_netlist=netlist_text
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")
