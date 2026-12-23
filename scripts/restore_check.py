"""restore_check.py - sanity checks on restored data."""
def checks(rows, expected_min, newest_allowed_age, now):
    newest = max((r["at"] for r in rows), default=0)
    return {"count": len(rows) >= expected_min, "fresh": now - newest <= newest_allowed_age}

if __name__ == "__main__":
    print(checks([{"at": 990}, {"at": 995}], 2, 60, 1000))
