from x12kit import parse_interchange

ISA = "ISA*00*          *00*          *02*SHIPPERX       *02*CARRIERY       *230207*0930*U*00401*000000417*0*P*>~"
TENDER = "GS*SM*SHIPPERX*CARRIERY*20230207*0930*417*X*004010~ST*204*0001~B2**CARY**LOAD123**PP~S5*1*CL~SE*4*0001~GE*1*417~IEA*1*000000417~"


def test_204_load_tender():
    interchange = parse_interchange(ISA + TENDER)
    assert interchange.sender == "SHIPPERX"
    assert interchange.receiver == "CARRIERY"
    st = interchange.transactions[0]
    assert (st.code, st.control_number) == ("204", "0001")
    assert [s[0] for s in st.segments] == ["B2", "S5"]
