import networkx as nx
from typing import List
from circuitlib.parser import Netlist, Component

class CircuitGraph:
    """Builds a graph representation of the circuit."""

    def __init__(self, netlist: Netlist):
        self.netlist = netlist
        self.graph = nx.Graph()
        self._build_graph()

    def _build_graph(self) -> None:
        """Builds the graph where nodes are electrical nodes and edges are components."""
        for comp in self.netlist.components:
            # SPICE components connect nodes.
            # R1 connects nodes 1 and 2.
            # We add an edge between 1 and 2, and store component info as edge data.

            # This handles components with 2 nodes (R, C, L, V, I)
            if len(comp.nodes) == 2:
                self.graph.add_edge(
                    comp.nodes[0],
                    comp.nodes[1],
                    component=comp.name,
                    value=comp.value
                )
            elif len(comp.nodes) > 2:
                # For 3-node components (like transistors), we'll need a different approach
                # (e.g., star graph representation), but for now, let's just add edges
                # to all pairs to represent connections.
                for i in range(len(comp.nodes)):
                    for j in range(i + 1, len(comp.nodes)):
                        self.graph.add_edge(
                            comp.nodes[i],
                            comp.nodes[j],
                            component=comp.name,
                            type="transistor_connection"
                        )

    def get_nodes(self) -> List[str]:
        return list(self.graph.nodes())

    def is_connected(self) -> bool:
        """Checks if all components are part of the same connected subgraph."""
        return bool(nx.is_connected(self.graph))

    def get_neighbors(self, node: str) -> List[str]:
        return list(self.graph.neighbors(node))
