"""snapshot_age.py - hours since the newest completed copy."""
def age_hours(copies, now):
    done = [c["at"] for c in copies if c["state"] == "completed"]
    return None if not done else (now - max(done)) / 3600

if __name__ == "__main__":
    print(age_hours([{"at": 0, "state": "completed"}, {"at": 7200, "state": "pending"}], 10800))
