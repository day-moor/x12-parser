# x12-parser (Daymoor fork of x12kit)

A small, dependency-free parser for ANSI X12 EDI interchanges, forked from **x12kit 0.9.4**
(https://x12kit.example.org, MIT) when upstream went quiet in 2023. We keep upstream's history below
our own commits; see `UPSTREAM.md` for what we changed and why.

Daymoor uses it in carrier-sync and the EDI replay tooling for:

- 204 Motor Carrier Load Tender and 990 Response to a Load Tender (upstream),
- 214 Transportation Carrier Shipment Status (added here: AT7 and MS1 segments),
- strict handling of test interchanges (ISA15 = `T`).

```python
from x12kit import parse_interchange

interchange = parse_interchange(open("tender.x12").read())
for st in interchange.transactions:
    print(st.code, st.control_number)
```

Installed from our internal package index, not from the public one:

```sh
pip install --index-url https://pypi.int.daymoor.dev/simple daymoor-x12==0.9.4+daymoor.3
```

Maintainers and signing keys: `MAINTAINERS.md`.
