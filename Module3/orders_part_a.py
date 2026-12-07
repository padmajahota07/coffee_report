"""
Practice: Harbour Coffee orders summary - Part A (step by step, no functions)
Run from the folder that contains harbour_orders_sample.csv.
"""
import csv

FILE = "harbour_orders_sample.csv"

# Step 1: read the file with csv.DictReader and print how many rows it has.
with open(FILE, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(f"Rows read: {len(rows)}")

# Step 2: total revenue (quantity x unit_price), skipping rows that can't be
# converted. Print the total and the skipped order IDs.
total = 0.0
skipped = []

for row in rows:
    try:
        value = int(row["quantity"]) * float(row["unit_price"])
    except ValueError:
        skipped.append(row["order_id"])
        continue
    total += value

print(f"Total revenue: £{total:,.2f}")
print(f"Skipped orders: {', '.join(skipped)}")

# Step 3: revenue by store, highest first, printed as a neat table.
by_store = {}

for row in rows:
    try:
        value = int(row["quantity"]) * float(row["unit_price"])
    except ValueError:
        continue
    by_store[row["store"]] = by_store.get(row["store"], 0) + value

print()
print(f"{'Store':<12}{'Revenue':>10}")
print("-" * 22)
for store, revenue in sorted(by_store.items(), key=lambda item: item[1], reverse=True):
    print(f"{store:<12}{'£' + format(revenue, ',.2f'):>10}")
