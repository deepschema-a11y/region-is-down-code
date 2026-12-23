"""at_risk.py - estimate writes that may be lost."""
def estimate(lag_seconds, writes_per_second):
    return round(lag_seconds * writes_per_second)

if __name__ == "__main__":
    print(estimate(40, 12))
