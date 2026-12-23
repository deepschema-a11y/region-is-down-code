"""sla_window.py - monthly availability from minutes of outage."""
def availability(down_minutes, days=30):
    return round(100 * (1 - down_minutes / (days * 24 * 60)), 3)

if __name__ == "__main__":
    print(availability(43), availability(870))
