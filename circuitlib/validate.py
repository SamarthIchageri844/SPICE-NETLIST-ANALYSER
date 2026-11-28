from circuitlib.parser import Netlist
from circuitlib.graph import CircuitGraph
from typing import List

class CircuitValidator:
    """Validates the circuit netlist for common errors."""

    def __init__(self, netlist: Netlist):
        self.netlist = netlist
        self.graph_obj = CircuitGraph(netlist)

    def validate(self) -> List[str]:
        errors = []

        # 1. Check for ground
        all_nodes = self.graph_obj.get_nodes()
        if '0' not in all_nodes:
            errors.append("Error: No ground node (0) found.")

        # 2. Check for dangling nodes (degree 1)
        # Note: A node with only one component connection might be invalid
        # depending on the circuit, but usually it's a mistake.
        for node in all_nodes:
            if node == '0':
                continue # Ground is allowed to have only one connection

            degree = self.graph_obj.graph.degree(node)
            if degree < 2:
                errors.append(f"Warning: Dangling node detected: {node}")

        return errors
