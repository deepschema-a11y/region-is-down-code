"""health.py - ready only when the critical dependencies answer."""
def status(results, critical=("database",)):
    failed = [n for n, ok in results.items() if not ok]
    code = 503 if any(n in critical for n in failed) else 200
    return code, failed

if __name__ == "__main__":
    print(status({"database": True, "email": False}))
    print(status({"database": False, "email": True}))
