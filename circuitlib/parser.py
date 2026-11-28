import re
from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from circuitlib.exceptions import SpiceParsingError

@dataclass
class Component:
    name: str
    nodes: List[str]
    value: float
    unit: str = ""
    raw_line: str = ""

@dataclass
class Netlist:
    title: str
    components: List[Component]
    models: List[str]
    commands: List[str]

class SpiceParser:
    """A basic SPICE netlist parser."""

    def __init__(self) -> None:
        self.components: List[Component] = []
        self.models: List[str] = []
        self.commands: List[str] = []
        self.title: str = "Untitled Circuit"

    def parse_value(self, val_str: str) -> float:
        """Convert SPICE values (e.g., 1k, 10u) to float."""
        multipliers = {
            't': 1e12, 'g': 1e9, 'meg': 1e6, 'k': 1e3,
            'm': 1e-3, 'u': 1e-6, 'n': 1e-9, 'p': 1e-12, 'f': 1e-15
        }

        val_str = val_str.lower()
        match = re.match(r'([\d.]+)([a-z]*)', val_str)
        if not match:
            return 0.0

        num = float(match.group(1))
        suffix = match.group(2)

        if suffix in multipliers:
            return num * multipliers[suffix]
        return num

    def parse(self, text: str) -> Netlist:
        lines = text.strip().split('\n')
        if not lines:
            raise SpiceParsingError("Empty netlist provided.")

        if not lines[0].startswith('*') and not lines[0].startswith('.'):
            self.title = lines[0].strip()
            lines = lines[1:]

        for line in lines:
            line = line.strip()
            if not line or line.startswith('*'):
                continue

            if line.startswith('.'):
                if line.lower().startswith('.model'):
                    self.models.append(line)
                elif not line.lower().startswith('.end'):
                    self.commands.append(line)
                continue

            parts = line.split()
            if len(parts) >= 3:
                name = parts[0]
                value_str = parts[-1]
                nodes = parts[1:-1]

                try:
                    value = self.parse_value(value_str)
                    comp = Component(
                        name=name,
                        nodes=nodes,
                        value=value,
                        raw_line=line
                    )
                    self.components.append(comp)
                except ValueError:
                    raise SpiceParsingError(f"Invalid component value in line: {line}")

        return Netlist(self.title, self.components, self.models, self.commands)

def parse_netlist(text: str) -> Netlist:
    parser = SpiceParser()
    return parser.parse(text)
