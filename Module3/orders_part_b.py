"""
Practice: Harbour Coffee orders summary - Part B (refactored into functions)
Run from the folder that contains harbour_orders_sample.csv.
"""
import csv


def load_rows(path):
    """Read a CSV file and return its rows as a list of dictionaries."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line_value(row):
    """Return quantity x unit_price for one order row.

    Returns None if either value can't be converted to a number.
    """
    try:
        return int(row["quantity"]) * float(row["unit_price"])
    except ValueError:
        return None


def revenue_by_store(rows):
    """Return a dict of store -> total revenue, skipping rows with bad values."""
    totals = {}
    for row in rows:
        value = line_value(row)
        if value is None:
            continue
        totals[row["store"]] = totals.get(row["store"], 0) + value
    return totals


if __name__ == "__main__":
    rows = load_rows("harbour_orders_sample.csv")
    print(f"Rows read: {len(rows)}")

    values = [line_value(row) for row in rows]
    total = sum(v for v in values if v is not None)
    skipped = [row["order_id"] for row, v in zip(rows, values) if v is None]
    print(f"Total revenue: £{total:,.2f}")
    print(f"Skipped orders: {', '.join(skipped)}")

    print()
    print(f"{'Store':<12}{'Revenue':>10}")
    print("-" * 22)
    stores = revenue_by_store(rows)
    for store, revenue in sorted(stores.items(), key=lambda item: item[1], reverse=True):
        print(f"{store:<12}{'£' + format(revenue, ',.2f'):>10}")
