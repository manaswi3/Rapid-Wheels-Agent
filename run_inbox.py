import json
import time
from actions import reset_all
from agent import run_agent

WAIT = 6     # seconds of rest between messages
# INBOX = json.load(open("inbox_practice.json", encoding="utf-8"))
INBOX = json.load(open("inbox_client_test.json", encoding="utf-8"))

reset_all()     # every run starts from the same register and an empty waiting list
rows = []
for item in INBOX:
    try:
        row = run_agent(item["text"], item["from"])
    except Exception as e:
        row = {"status": "needs_person", "actions": [],
               "requests": 0,
               "summary": "The agent stopped: " + str(e)[:60]}
    row["id"] = item["id"]
    row["from"] = item["from"]
    rows.append(row)
    print(row["id"], "|", row["from"], "|", row["status"], "|", row["summary"])
    time.sleep(WAIT)

with open("report.json", "w", encoding="utf-8") as f:
    json.dump(rows, f, indent=2)

# ---------- The report: what a manager reads ----------
# count = {}
# for row in rows:
#     count[row["status"]] = count.get(row["status"], 0) + 1
# print("Messages handled:", len(rows), count)
# print("Bookings waiting for a person:", len(PENDING))
# print("A person should look at:")
# for row in rows:
#     if row["status"] == "needs_person":
#         print("  ", row["id"], "from", row["from"], "|", row["summary"])
