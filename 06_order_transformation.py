# Task 1 — Keep only order_id and amount for all orders.
# Expected output:
# [{'order_id': '101', 'amount': 10},
#  {'order_id': '102', 'amount': 20},
#  {'order_id': '103', 'amount': 15}]

orders = [
    {"order_id": "101", "amount": 10, "status": "paid"},
    {"order_id": "102", "amount": 20, "status": "pending"},
    {"order_id": "103", "amount": 15, "status": "paid"},
]

new_list = []

for i in orders:
    order_id = i["order_id"]
    amount = i["amount"]
    new_order = {"order_id": order_id, "amount": amount}
    new_list.append(new_order)

print(new_list)

# Task 2 — Keep only paid orders, selecting order_id and amount.
# Expected output:
# [{'order_id': '101', 'amount': 10},
#  {'order_id': '103', 'amount': 15}]

paid_orders = []

for j in orders:
    order_id = j["order_id"]
    amount = j["amount"]
    status = j["status"]
    if status == "paid":
        paid_order = {"order_id": order_id, "amount": amount}
        paid_orders.append(paid_order)

print(paid_orders)
        
 
# Task 3 — Convert amounts to cents and rename the field to amount_cents.
# Expected output:
# [{'order_id': '101', 'amount_cents': 1000},
#  {'order_id': '102', 'amount_cents': 2000},
#  {'order_id': '103', 'amount_cents': 1500}]

orders_in_cents = []

for k in orders:
    order_id = k["order_id"]
    amount = k["amount"]*100
    cents_dict = {"order_id":order_id, "amount_cents":amount}
    orders_in_cents.append(cents_dict)

print(orders_in_cents)



