"""tiering.py - assign a tier from hourly cost and data sensitivity."""
def tier(hour_cost, loses_money_data):
    if loses_money_data or hour_cost >= 5000:
        return 1
    return 2 if hour_cost >= 500 else 3

if __name__ == "__main__":
    for name, cost, money in [("invoices", 9000, True), ("reminders", 800, False), ("analytics", 50, False)]:
        print(name, tier(cost, money))
