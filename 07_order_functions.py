orders = [
    {"order_id": "101", "amount": 10, "status": "paid"},
    {"order_id": "102", "amount": 20, "status": "pending"},
    {"order_id": "103", "amount": 15, "status": "paid"},
]


# Task 1 — Return paid orders with only order_id and amount.
# Expected output for each call:
# [{'order_id': '101', 'amount': 10},
#  {'order_id': '103', 'amount': 15}]

def get_paid_orders(orders):
    paid_orders = []
    for i in orders:
        order_id = i["order_id"]
        amount = i["amount"]
        status = i["status"]
        new_order = {"order_id":order_id, "amount":amount}
        if status == "paid":
            paid_orders.append(new_order)
        
    return paid_orders


print(get_paid_orders(orders))
print(get_paid_orders(orders))


# Task 2 — Return orders matching the requested status.
# Expected output for "pending":
# [{'order_id': '102', 'amount': 20}]
# Expected output for "cancelled":
# []


def get_orders_by_status(orders, target_status):
    target_status_list = []
    for j in orders:
        order_id = j["order_id"]
        amount = j["amount"]
        status = j["status"]
        new_order = {"order_id":order_id, "amount":amount}
        if status == target_status:
            target_status_list.append(new_order)
    return target_status_list

print(get_orders_by_status(orders, "pending"))
print(get_orders_by_status(orders, "cancelled"))


# Task 3 — Return the total amount of the supplied orders.
# Expected output for all orders: 45
# Expected output after filtering paid orders: 25

def get_total_amount(orders):
    total_amount = 0
    for k in orders:
        amount = k["amount"]
        total_amount += amount
    return total_amount

print(get_total_amount(orders))
        
paid = get_orders_by_status(orders, "paid")
print(get_total_amount(paid))