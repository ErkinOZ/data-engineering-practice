orders = [
    {"order_id": "101", "amount": 10},
    {"order_id": None, "amount": 20},
    {"order_id": "103", "amount": 15},
    {"order_id": "", "amount": 8},
    {"amount": 5},
]


# Task 1 — Reject orders with missing, None, or empty IDs.
# Expected: 2 valid orders (101, 103), 3 rejected orders.

valid_orders = []
rejected_orders = []


for i in orders:
    order_id = i.get("order_id")
    if order_id != None and order_id != "":
        valid_orders.append(i)
    elif order_id is None or order_id == "":
        rejected_orders.append(i)


print(valid_orders)
print(rejected_orders)


# Task 2 — Accept only orders with amounts greater than zero.
# Expected: 1 valid order (101), 4 rejected orders.

orders = [
    {"order_id": "101", "amount": 10},
    {"order_id": "102", "amount": 0},
    {"order_id": "103", "amount": -5},
    {"order_id": "104", "amount": None},
    {"order_id": "105"},
]

valid_orders = []
rejected_orders = []

for j in orders:
    order_id = j["order_id"]
    amount = j.get("amount")
    if amount is not None and amount > 0:
        valid_orders.append(j)
    else:
        rejected_orders.append(j)

print(valid_orders)

print(rejected_orders)


# Task 3 — Validate both order IDs and positive amounts.
# Expected: 2 valid orders (101, 106), 4 rejected orders.

orders = [
    {"order_id": "101", "amount": 10},
    {"order_id": None, "amount": 20},
    {"order_id": "103", "amount": -5},
    {"order_id": "", "amount": 8},
    {"order_id": "105"},
    {"order_id": "106", "amount": 15},
]

valid = []
reject = []

for k in orders:
    order_id = k.get("order_id")
    amount = k.get("amount")
    if order_id is not None and order_id != "" and amount is not None and amount > 0:
        valid.append(k)
    else:
        reject.append(k)

print(valid)
print(reject)



