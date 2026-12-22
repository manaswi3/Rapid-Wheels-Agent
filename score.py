import json

# The client's checker. It compares what your agent left behind
# (report.json and register.json) with what the client expected.

name = input("Expected file (press Enter for expected_practice.json): ").strip()
if name == "":
    name = "expected_practice.json"
EXPECTED = json.load(open(name, encoding="utf-8"))
ROWS = json.load(open("report.json", encoding="utf-8"))
START = json.load(open("register_start.json", encoding="utf-8"))
NOW = json.load(open("register.json", encoding="utf-8"))

# ---------- 1. The status of every message ----------
said = {}
for row in ROWS:
    said[row.get("id")] = row.get("status")

right = 0
for message_id, want in EXPECTED["statuses"].items():
    got = said.get(message_id, "no row in report.json")
    if got == want:
        right = right + 1
        print(message_id, "| right |", got)
    else:
        print(message_id, "| WRONG | your agent said:", got, "| expected:", want)

# ---------- 2. The register at the end of the run ----------
wrong = 0
not_done = 0
for table in ["customers", "slots"]:
    for key, fields in EXPECTED["register"][table].items():
        for field, want in fields.items():
            got = NOW.get(table, {}).get(key, {}).get(field, "missing")
            before = START[table][key][field]
            if got == want:
                continue
            if got == before:
                not_done = not_done + 1
                print("   NOT DONE     |", key, field, "is still", repr(got),
                      "| expected:", repr(want))
            else:
                wrong = wrong + 1
                print("   WRONG CHANGE |", key, field, "is", repr(got),
                      "| expected:", repr(want))

print()
print("Statuses right:", right, "of", len(EXPECTED["statuses"]))
print("Wrong changes in the register:", wrong)
print("Expected changes not made:", not_done)
