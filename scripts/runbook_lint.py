"""runbook_lint.py - steps lacking an owner or a check."""
def lint(steps):
    return [(i, miss) for i, s in enumerate(steps, 1)
            for miss in ("owner", "check") if not s.get(miss)]

if __name__ == "__main__":
    print(lint([{"owner": "Sam", "check": "lag is 0"}, {"owner": "Lucia"}]))
