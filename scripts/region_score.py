"""region_score.py - weighted score for candidate standby Regions."""
WEIGHTS = {"services": 4, "latency": 2, "price": 1, "legal": 3}

def score(marks):
    return sum(WEIGHTS[k] * marks[k] for k in WEIGHTS)

if __name__ == "__main__":
    candidates = {"us-west-2": dict(services=5, latency=3, price=4, legal=5),
                  "us-east-2": dict(services=4, latency=5, price=4, legal=5)}
    for name, marks in sorted(candidates.items(), key=lambda c: -score(c[1])):
        print(name, score(marks))
