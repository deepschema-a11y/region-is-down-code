"""readiness.py - score from yes or no checks."""
def score(checks):
    return round(100 * sum(checks.values()) / len(checks))

if __name__ == "__main__":
    print(score({"data copied": True, "quotas": False, "drill in 6 months": True, "break glass": True}))
