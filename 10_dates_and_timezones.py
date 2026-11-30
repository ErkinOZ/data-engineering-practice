from datetime import datetime
from datetime import timezone


# Task 1 — Parse date strings and collect invalid values.
# Expected valid dates:
# [datetime.date(2026, 11, 3), datetime.date(2026, 11, 4)]
# Expected invalid values: ['invalid', '2026-02-30', '']


dates = ["2026-11-03", "2026-11-04", "invalid", "2026-02-30", ""]

valid = []
invalid = []

for i in dates:
    try:
        convert = datetime.strptime(i, "%Y-%m-%d").date()
        valid.append(convert)
    except ValueError:
        invalid.append(i)

print(valid)
print(invalid)

# Task 2 — Keep orders dated November 4, 2026 or later.
# Compare parsed date objects with the cutoff date.
# Expected output:
# [{'order_id': '102', 'date': '2026-11-04'},
#  {'order_id': '103', 'date': '2026-11-05'}]

orders = [
    {"order_id": "101", "date": "2026-11-03"},
    {"order_id": "102", "date": "2026-11-04"},
    {"order_id": "103", "date": "2026-11-05"},
]

filtered_orders = []


cutoff = datetime.strptime("2026-11-04", "%Y-%m-%d").date()

for j in orders:
    date = datetime.strptime(j["date"], "%Y-%m-%d").date()
    if date >= cutoff:
        filtered_orders.append(j)

print(filtered_orders)



# Task 3 — Parse a timestamp with a UTC offset and convert it to UTC.
# Both datetime objects represent the same moment.
# Expected original: 2026-11-04 09:30:00-05:00
# Expected UTC:      2026-11-04 14:30:00+00:00


timestamp = "2026-11-04T09:30:00-05:00"

parse = datetime.fromisoformat(timestamp)
conv = parse.astimezone(timezone.utc)

print(parse)
print(conv)