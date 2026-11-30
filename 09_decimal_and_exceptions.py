from decimal import Decimal, InvalidOperation

# Task 1 — Convert text amounts to Decimal and collect invalid strings.
# Expected valid amounts:
# [Decimal('29.90'), Decimal('15.00'), Decimal('10.50')]
# Expected invalid amounts: ['', 'invalid']

amounts = ["29.90", "15.00", "", "invalid", "10.50"]

valid = []
invalid_amounts = []

for i in amounts:
    try:
        convert = Decimal(i)
        valid.append(convert)
    except InvalidOperation:
        invalid_amounts.append(i)

print(valid)
print(invalid_amounts)

# Task 2 — Sum successfully converted amounts and collect invalid strings.
# Expected total: 55.40
# Expected invalid amounts: ['', 'invalid']

total = Decimal("0")
invalid_list = []

for j in amounts:
    try:
        convert_1 = Decimal(j)
        total += convert_1
    except InvalidOperation:
        invalid_list.append(j)

print("Total:", total)
print("Invalid amounts:", invalid_list)

# Task 3 — Accept only positive Decimal amounts.
# Reject zero, negative amounts, and strings that cannot be converted.
# Expected valid amounts: [Decimal('29.90'), Decimal('10.50')]
# Expected rejected strings: ['0', '-5.00', '', 'invalid']

amounts = ["29.90", "0", "-5.00", "", "invalid", "10.50"]

valid = []
rejected = []

for k in amounts:
    try:
        convert = Decimal(k)
        if convert > 0:
            valid.append(convert)
        else:
            rejected.append(k)
    except InvalidOperation:
        rejected.append(k)


print(valid)
print(rejected)