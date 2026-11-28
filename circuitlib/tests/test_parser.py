import pytest
from circuitlib.parser import parse_netlist

def test_voltage_divider_parsing() -> None:
    netlist_text = """
    Voltage Divider Circuit
    V1 1 0 10
    R1 1 2 1k
    R2 2 0 1k
    .end
    """
    netlist = parse_netlist(netlist_text)

    assert netlist.title == "Voltage Divider Circuit"
    assert len(netlist.components) == 3

    # Check V1
    v1 = next(c for c in netlist.components if c.name == "V1")
    assert v1.nodes == ["1", "0"]
    assert v1.value == 10.0

    # Check R1
    r1 = next(c for c in netlist.components if c.name == "R1")
    assert r1.nodes == ["1", "2"]
    assert r1.value == 1000.0

    # Check R2
    r2 = next(c for c in netlist.components if c.name == "R2")
    assert r2.nodes == ["2", "0"]
    assert r2.value == 1000.0

if __name__ == "__main__":
    pytest.main([__file__])
