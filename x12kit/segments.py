from __future__ import annotations

# Segments this parser understands beyond the envelope. AT7 and MS1 were added in the Daymoor fork
# for 214 shipment status messages.
KNOWN = {
    "204": {"B2", "B2A", "L11", "S5", "N1", "N3", "N4", "G62", "AT8", "L3"},
    "990": {"B1", "N9", "K1"},
    "214": {"B10", "L11", "AT7", "MS1", "MS2", "N1", "N4", "AT8"},
}


def split_segments(text: str) -> list[list[str]]:
    """Split an interchange into segments and elements, reading the separators from the ISA header
    (element separator at position 3, segment terminator after ISA16)."""
    text = text.strip()
    if not text.startswith("ISA") or len(text) < 106:
        return []
    element = text[3]
    terminator = text[105]
    return [s.strip().split(element) for s in text.split(terminator) if s.strip()]
