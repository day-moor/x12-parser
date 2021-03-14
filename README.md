# x12kit

A small, dependency-free parser for ANSI X12 EDI interchanges: envelopes (ISA/GS/ST), separators read
from the ISA header, and the segment sets of the 204 load tender and the 990 response.

```python
from x12kit import parse_interchange

interchange = parse_interchange(open("tender.x12").read())
for st in interchange.transactions:
    print(st.code, st.control_number)
```

Documentation: https://x12kit.example.org
