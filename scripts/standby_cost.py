"""standby_cost.py - monthly estimate from quantities and your own unit prices."""
def monthly(items):
    return sum(qty * price for qty, price in items.values())

if __name__ == "__main__":
    items = {"replicated GB": (4000, 0.023), "transfer GB": (1500, 0.02), "standby instance hours": (1460, 0.17)}
    print(round(monthly(items), 2))
