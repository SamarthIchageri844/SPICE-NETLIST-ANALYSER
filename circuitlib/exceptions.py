class SpiceError(Exception):
    """Base class for exceptions in this module."""
    pass

class SpiceParsingError(SpiceError):
    """Raised when there is an error parsing the netlist."""
    pass

class CircuitValidationError(SpiceError):
    """Raised when the circuit configuration is invalid."""
    pass
