import sys
import os
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QPushButton, QFileDialog, QTableWidget,
                             QTableWidgetItem, QLabel, QTextEdit, QSplitter)
from PyQt6.QtCore import Qt

# Import from our core library
from circuitlib.parser import parse_netlist
from circuitlib.validate import CircuitValidator
from circuitlib.analyze import DCSolver

class CircuitAnalyzerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SPICE Netlist Analyzer")
        self.resize(1000, 700)
        self.netlist = None

        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Top Bar: File Controls
        top_bar = QHBoxLayout()
        self.open_btn = QPushButton("Open Netlist (.cir)")
        self.open_btn.clicked.connect(self.open_file)
        self.solve_btn = QPushButton("Run DC Analysis")
        self.solve_btn.setEnabled(False)
        self.solve_btn.clicked.connect(self.run_analysis)

        top_bar.addWidget(self.open_btn)
        top_bar.addWidget(self.solve_btn)
        top_bar.addStretch()
        main_layout.addLayout(top_bar)

        # Main Splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left Panel: Component Table
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.addWidget(QLabel("Components"))
        self.comp_table = QTableWidget(0, 3)
        self.comp_table.setHorizontalHeaderLabels(["Name", "Nodes", "Value"])
        left_layout.addWidget(self.comp_table)
        splitter.addWidget(left_widget)

        # Right Panel: Results & Validation
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)

        right_layout.addWidget(QLabel("Validation & Analysis Results"))
        self.results_area = QTextEdit()
        self.results_area.setReadOnly(True)
        right_layout.addWidget(self.results_area)

        splitter.addWidget(right_widget)

        main_layout.addWidget(splitter)

    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Open SPICE Netlist", "", "Netlist Files (*.cir *.spice);;All Files (*)")
        if file_path:
            with open(file_path, 'r') as f:
                content = f.read()
                self.netlist = parse_netlist(content)
                self.update_ui_after_load()

    def update_ui_after_load(self):
        if not self.netlist:
            return

        # Update Table
        self.comp_table.setRowCount(0)
        for comp in self.netlist.components:
            row = self.comp_table.rowCount()
            self.comp_table.insertRow(row)
            self.comp_table.setItem(row, 0, QTableWidgetItem(comp.name))
            self.comp_table.setItem(row, 1, QTableWidgetItem(", ".join(comp.nodes)))
            self.comp_table.setItem(row, 2, QTableWidgetItem(f"{comp.value}"))

        # Run Validation
        validator = CircuitValidator(self.netlist)
        errors = validator.validate()

        self.results_area.clear()
        if errors:
            self.results_area.append("VALIDATION ISSUES:")
            for err in errors:
                self.results_area.append(f"• {err}")
        else:
            self.results_area.append("Circuit validation passed!")

        self.solve_btn.setEnabled(True)

    def run_analysis(self):
        if not self.netlist:
            return

        solver = DCSolver(self.netlist)
        results = solver.solve()

        self.results_area.append("\nDC OPERATING POINT ANALYSIS:")
        if "error" in results:
            self.results_area.append(f"Error: {results['error']}")
        else:
            for node, voltage in results.items():
                self.results_area.append(f"Node {node}: {voltage:.4f} V")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CircuitAnalyzerApp()
    window.show()
    sys.exit(app.exec())
