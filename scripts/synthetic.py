"""synthetic.py - run named steps and report the first failure."""
def journey(steps):
    for name, step in steps:
        if not step():
            return f"failed at {name}"
    return "ok"

if __name__ == "__main__":
    print(journey([("login", lambda: True), ("create", lambda: True), ("view", lambda: False)]))
