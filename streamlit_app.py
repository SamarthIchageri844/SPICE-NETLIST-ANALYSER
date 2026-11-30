import streamlit as st
import pandas as pd
import numpy as np
import networkx as nx
import re
from dataclasses import dataclass
from typing import List, Dict, Union

# --- CORE LIBRARY LOGIC (Inlined for Cloud Deployment) ---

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
    def __init__(self):
        self.components = []
        self.models = []
        self.commands = []
        self.title = "Untitled Circuit"

    def parse_value(self, val_str: str) -> float:
        multipliers = {'t': 1e12, 'g': 1e9, 'meg': 1e6, 'k': 1e3, 'm': 1e-3, 'u': 1e-6, 'n': 1e-9, 'p': 1e-12, 'f': 1e-15}
        val_str = val_str.lower()
        match = re.match(r'([\d.]+)([a-z]*)', val_str)
        if not match: return 0.0
        num = float(match.group(1))
        suffix = match.group(2)
        return num * multipliers.get(suffix, 1.0)

    def parse(self, text: str) -> Netlist:
        lines = text.strip().split('\n')
        if not lines: return Netlist(self.title, [], [], [])
        if not lines[0].startswith('*') and not lines[0].startswith('.'):
            self.title = lines[0].strip()
            lines = lines[1:]
        for line in lines:
            line = line.strip()
            if not line or line.startswith('*'): continue
            if line.startswith('.'):
                if line.lower().startswith('.model'): self.models.append(line)
                continue
            parts = line.split()
            if len(parts) >= 3:
                try:
                    self.components.append(Component(name=parts[0], nodes=parts[1:-1], value=self.parse_value(parts[-1]), raw_line=line))
                except: continue
        return Netlist(self.title, self.components, self.models, self.commands)

class CircuitValidator:
    def __init__(self, netlist: Netlist):
        self.netlist = netlist
    def validate(self) -> List[str]:
        nodes = set([n for c in self.netlist.components for n in c.nodes])
        errors = []
        if '0' not in nodes: errors.append("Error: No ground node (0) found.")
        return errors

class DCSolver:
    def __init__(self, netlist: Netlist):
        self.netlist = netlist
        self.nodes = sorted(list(set([n for c in netlist.components for n in c.nodes if n != '0'])))
        self.node_map = {node: i for i, node in enumerate(self.nodes)}
        self.size = len(self.nodes)

    def solve(self) -> Dict[str, float]:
        if self.size == 0: return {}
        G = np.zeros((self.size, self.size))
        I = np.zeros(self.size)
        for comp in self.netlist.components:
            if comp.name.startswith('R'):
                n1, n2 = comp.nodes
                g = 1.0 / comp.value
                for n, sign in [(n1, 1), (n2, -1)]:
                    if n != '0':
                        idx = self.node_map[n]
                        G[idx, idx] += g
                        other = n2 if n == n1 else n1
                        if other != '0': G[idx, self.node_map[other]] -= g
            elif comp.name.startswith('V'):
                n1, n2 = comp.nodes
                if n2 == '0':
                    idx = self.node_map[n1]
                    G[idx, :] = 0
                    G[idx, idx] = 1.0
                    I[idx] = comp.value
        try:
            voltages = np.linalg.solve(G, I)
            return {node: voltages[i] for node, i in self.node_map.items()}
        except: return {"error": "Matrix singular"}

# --- STREAMLIT UI ---

st.set_page_config(page_title="SPICE Analyzer", page_icon="⚡")
st.title("⚡ SPICE Netlist Analyzer")
st.markdown("Upload a SPICE netlist file to analyze your circuit in the cloud.")

uploaded_file = st.file_uploader("Choose a .cir or .spice file", type=['cir', 'spice'])

if uploaded_file:
    content = uploaded_file.getvalue().decode("utf-8")
    parser = SpiceParser()
    netlist = parser.parse(content)

    st.subheader(f"Circuit: {netlist.title}")

    validator = CircuitValidator(netlist)
    errors = validator.validate()
    if errors:
        for err in errors: st.error(err)
    else:
        st.success("Circuit validation passed!")
        solver = DCSolver(netlist)
        results = solver.solve()

        if "error" in results:
            st.error(results["error"])
        else:
            st.subheader("DC Analysis Results")
            st.table(pd.DataFrame(list(results.items()), columns=['Node', 'Voltage (V)']))

    st.subheader("Components")
    st.table(pd.DataFrame([{"Name": c.name, "Nodes": ", ".join(c.nodes), "Value": c.value} for c in netlist.components]))

st.sidebar.info("Built with passion for EE and Python.")
