"""overdue.py - tests past their interval."""
INTERVAL = {"restore": 30, "tabletop": 90, "breakglass": 90, "shift": 180}

def overdue(last_done_day, today):
    return [k for k, days in INTERVAL.items() if today - last_done_day.get(k, -10**6) > days]

if __name__ == "__main__":
    print(overdue({"restore": 350, "tabletop": 200, "shift": 300}, 360))
