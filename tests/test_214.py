from x12kit import parse_interchange

ISA = "ISA*00*          *00*          *02*DMRF           *02*CARRIERTEST    *250211*1015*U*00401*000004211*0*P*>~"
STATUS = "GS*QM*DMRF*CARRIERTEST*20250211*1015*4211*X*004010~ST*214*0001~B10*418203377*DMF-2026-000123*DMRF~AT7*X6*NS***20250211*1015*ET~MS1*HAMILTON*ON*CA~SE*5*0001~GE*1*4211~IEA*1*000004211~"


def test_214_status_segments():
    interchange = parse_interchange(ISA + STATUS)
    assert interchange.sender == "DMRF"
    st = interchange.transactions[0]
    assert st.code == "214"
    assert [s[0] for s in st.segments][:3] == ["B10", "AT7", "MS1"]
