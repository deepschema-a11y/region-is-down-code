"""idempotent.py - run an action once per request key."""
def handle(key, action, seen):
    if key not in seen:
        seen[key] = action()
    return seen[key]

if __name__ == "__main__":
    seen, sent = {}, []
    for _ in range(3):
        handle("inv-42", lambda: sent.append("email") or "ok", seen)
    print(len(sent))
