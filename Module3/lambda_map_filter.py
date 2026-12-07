"""
Practice: rewrite three loops with lambda, map and filter, then as list
comprehensions, and decide which version is clearer.
Harbour Coffee data. VAT rate is 20%.
"""

VAT = 0.20
prices = [3.40, 2.20, 3.60, 3.80, 2.60, 5.50, 4.80]
orders = [12.40, 3.40, 8.80, 15.50, 6.80, 10.00, 22.10]
store_revenue = {"Leeds": 98.40, "York": 63.80, "Bradford": 45.00,
                 "Sheffield": 37.00, "Hull": 22.90}


# ---------------------------------------------------------------------------
# Loop 1: add VAT to every price
# ---------------------------------------------------------------------------
# Original loop
with_vat_loop = []
for price in prices:
    with_vat_loop.append(round(price * (1 + VAT), 2))

# map + lambda
with_vat_map = list(map(lambda price: round(price * (1 + VAT), 2), prices))

# List comprehension
with_vat_comp = [round(price * (1 + VAT), 2) for price in prices]

print("Loop 1 - prices with VAT")
print(with_vat_loop)
print(with_vat_map)
print(with_vat_comp)

# Review choice: the comprehension - it reads left to right like a sentence and
# needs no list(map(lambda ...)) wrapping to understand.


# ---------------------------------------------------------------------------
# Loop 2: keep orders of £10 or more
# ---------------------------------------------------------------------------
# Original loop
big_orders_loop = []
for order in orders:
    if order >= 10:
        big_orders_loop.append(order)

# filter + lambda
big_orders_filter = list(filter(lambda order: order >= 10, orders))

# List comprehension
big_orders_comp = [order for order in orders if order >= 10]

print("\nLoop 2 - orders of £10 or more")
print(big_orders_loop)
print(big_orders_filter)
print(big_orders_comp)

# Review choice: the comprehension - the condition sits right where you read
# it ("if order >= 10"), so the intent is obvious at a glance.


# ---------------------------------------------------------------------------
# Loop 3: sort stores by revenue, highest first
# ---------------------------------------------------------------------------
# Original loop (manual: repeatedly pick the highest remaining store)
remaining = dict(store_revenue)
ranked_loop = []
while remaining:
    best = None
    for store, revenue in remaining.items():
        if best is None or revenue > remaining[best]:
            best = store
    ranked_loop.append((best, remaining.pop(best)))

# sorted with a lambda key
ranked_sorted = sorted(store_revenue.items(), key=lambda item: item[1], reverse=True)

print("\nLoop 3 - stores by revenue, highest first")
print(ranked_loop)
print(ranked_sorted)

# Review choice: sorted with a lambda key - one line, uses Python's tested
# sort, and "key=revenue, reverse=True" states exactly what it does.
