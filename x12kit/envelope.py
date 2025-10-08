from __future__ import annotations

from dataclasses import dataclass, field

from .errors import TestInterchangeError, X12Error
from .segments import split_segments


@dataclass
class Transaction:
    code: str  # ST01: 204, 214, 990 ...
    control_number: str  # ST02
    segments: list[list[str]] = field(default_factory=list)


@dataclass
class Interchange:
    sender: str  # ISA06
    receiver: str  # ISA08
    control_number: str  # ISA13
    usage: str  # ISA15: P production, T test
    transactions: list[Transaction] = field(default_factory=list)


def parse_interchange(text: str, *, allow_test: bool = False) -> Interchange:
    segments = split_segments(text)
    if not segments or segments[0][0] != "ISA":
        raise X12Error("an interchange starts with ISA")
    isa = segments[0]
    interchange = Interchange(sender=isa[6].strip(), receiver=isa[8].strip(), control_number=isa[13], usage=isa[15])
    if interchange.usage == "T" and not allow_test:
        raise TestInterchangeError(f"interchange {interchange.control_number} is test data (ISA15=T)")
    current: Transaction | None = None
    for seg in segments[1:]:
        if seg[0] == "ST":
            current = Transaction(code=seg[1], control_number=seg[2])
            interchange.transactions.append(current)
        elif seg[0] == "SE":
            current = None
        elif current is not None:
            current.segments.append(seg)
    return interchange
