class X12Error(ValueError):
    """The interchange is not valid X12."""


class TestInterchangeError(X12Error):
    """ISA15 marks the interchange as test data and the caller did not allow it."""
