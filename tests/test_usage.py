import pytest

from x12kit import TestInterchangeError, parse_interchange

TEST_ISA = "ISA*00*          *00*          *02*DMRF           *02*CARRIERTEST    *251008*0800*U*00401*000009001*0*T*>~"
BODY = "GS*QM*DMRF*CARRIERTEST*20251008*0800*9001*X*004010~ST*214*0001~B10*418203377*DMF-2026-000123*DMRF~SE*3*0001~GE*1*9001~IEA*1*000009001~"


def test_test_interchanges_are_rejected():
    with pytest.raises(TestInterchangeError):
        parse_interchange(TEST_ISA + BODY)


def test_test_interchanges_can_be_allowed():
    assert parse_interchange(TEST_ISA + BODY, allow_test=True).usage == "T"
