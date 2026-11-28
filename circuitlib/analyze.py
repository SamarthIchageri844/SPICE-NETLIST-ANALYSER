import numpy as np
from circuitlib.parser import Netlist
from typing import Dict

class DCSolver:
    """Solves DC operating point for the circuit."""

    def __init__(self, netlist: Netlist):
        self.netlist = netlist
        self.nodes = sorted(list(set([n for c in netlist.components for n in c.nodes if n != '0'])))
        self.node_map = {node: i for i, node in enumerate(self.nodes)}
        self.size = len(self.nodes)

    def solve(self) -> Dict[str, float]:
        """Performs DC Nodal Analysis using MNA for resistors and ground-referenced voltage sources."""
        if self.size == 0:
            return {}

        # G * V = I
        G = np.zeros((self.size, self.size))
        I = np.zeros(self.size)

        for comp in self.netlist.components:
            # Handle Resistors
            if comp.name.startswith('R'):
                n1, n2 = comp.nodes
                g = 1.0 / comp.value

                # Apply to G matrix
                for n, sign in [(n1, 1), (n2, -1)]:
                    if n != '0':
                        idx = self.node_map[n]
                        G[idx, idx] += g

                        other = n2 if n == n1 else n1
                        if other != '0':
                            G[idx, self.node_map[other]] -= g

            # Handle Voltage Sources connected to ground
            elif comp.name.startswith('V'):
                n1, n2 = comp.nodes
                # Simple case: Positive terminal is n1, negative is n2 (must be 0)
                if n2 == '0':
                    idx = self.node_map[n1]
                    # Fix node voltage by setting row in G and value in I
                    G[idx, :] = 0
                    G[idx, idx] = 1.0
                    I[idx] = comp.value

        try:
            voltages = np.linalg.solve(G, I)
            return {node: voltages[i] for node, i in self.node_map.items()}
        except np.linalg.LinAlgError:
            return {"error": "Matrix singular: Check for dangling components or missing references."}
