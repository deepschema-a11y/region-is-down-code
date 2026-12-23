"""param_gap.py - parameter names present in primary and absent in standby."""
def absent(primary_names, standby_names, skip_prefix="/local/"):
    return sorted(n for n in set(primary_names) - set(standby_names) if not n.startswith(skip_prefix))

if __name__ == "__main__":
    print(absent(["/app/db", "/app/key", "/local/x"], ["/app/db"]))
