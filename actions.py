# Actions-----------------
    # book_service
    # cancel_service
    # report

import json
import time

REGISTER = json.load(open("register.json",encoding="utf-8"))
# PENDING = json.load(open("pending.json", encoding="utf-8"))

def save_register():
    with open("register.json", "w", encoding="utf-8") as f:
        json.dump(REGISTER, f, indent=2)

def reset_register():
    # put the register back to how it was at the start of the day
    start = json.load(open("register_start.json", encoding="utf-8"))
    REGISTER.clear()
    REGISTER.update(start)
    save_register()

def check_customer(cust_id):
    if cust_id not in REGISTER["customers"]:
        return "Refused: there is no customer "+str(cust_id)
    return ""

def check_slot(cust_id, slot):
    customer = REGISTER["customers"][cust_id]
    print(customer)

    if customer["booked_slot"]:
        return "Refused: already booked."
    
    if customer["free_services_left"] == 0:
        return "Needs a person: no free services left for customer "+str(cust_id)

    # considering that we are getting slot in format of TUE-AM
    if slot not in REGISTER["slots"]:
        return "Invalid slot!"
    
    if REGISTER["slots"][slot]["places_left"] == 0:
            return "Refused: no slot available."
    return ""


def book_slot(cust_id, slot):
    req = check_slot(cust_id,slot)
    if req:
        return req
    customer = REGISTER["customers"][cust_id]
    customer["free_services_left"] = customer["free_services_left"]-1
    customer["booked_slot"] = slot
    REGISTER["slots"][slot]["places_left"]-=1
    save_register()
    return ("Your servicing slot is booked ")

def cancel_slot(cust_id):
    customer = REGISTER["customers"][cust_id]
    if customer["booked_slot"]=="":
        return "No recent booking found to cancel!"
    slot = customer["booked_slot"]
    customer["free_services_left"] = customer["free_services_left"]+1
    if slot in REGISTER["slots"]:
        REGISTER["slots"][slot]["places_left"]+=1
    customer["booked_slot"] = ""
    save_register()

    return "Cancelled your booking!!"
    

ACTIONS = {"book_slot":book_slot, "cancel_slot":cancel_slot}
CHECKS = {"book_slot":check_customer,"cancel_slot":check_customer}

def write_log(cust_id, action, args, result):
    line = [time.strftime("%Y-%m-%d %H:%M"), cust_id, action, args,
             result]
    with open("actions_log.txt", "a", encoding="utf-8") as f:
        f.write(json.dumps(line) + "\n")

def reset_all():
    # the register and the waiting list, back to how the day started
    reset_register()