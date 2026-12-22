# from agent import run_agent

# messages = []     # the notebook for this conversation
# while True:
#     question = input("ask> ")
#     if question == "quit":
#         break
#     if question == "new":
#         messages = []
#         print("--- new conversation ---")
#     else:
#         before = len(messages)
#         answer, used = run_agent(question, messages)
#         print("agent>", answer)
#         for m in messages[before:]:
#             if m["role"] == "tool":
#                 print("      ", m["content"].split("\n")[0])

from actions import REGISTER
from agent import run_agent

cust_id = ""
while True:
    if cust_id == "":
        cust_id = input("customer id> ").strip().upper()
        if cust_id == "QUIT":
            break
        if cust_id not in REGISTER["customers"]:
            print("No such customer. Try C201 to C205, or quit.")
            cust_id = ""
        continue

    question = input("ask> ").strip()
    if question == "quit":
        break
    if question == "new":
        cust_id = ""
        print("--- new conversation ---")
    elif question:
        try:
            report = run_agent(question, cust_id)
        except Exception as e:
            print("error:", e)
            continue
        print("status :", report["status"])
        print("summary:", report["summary"])
        for result in report["actions"]:
            print("action :", result)