"""pick_pattern.py - suggest a recovery pattern from RTO in minutes."""
def pattern(rto_minutes):
    for limit, name in [(5, "active-active"), (60, "warm standby"), (480, "pilot light")]:
        if rto_minutes <= limit:
            return name
    return "backup and restore"

if __name__ == "__main__":
    for rto in (1, 30, 240, 2880):
        print(rto, pattern(rto))
