"""breaker.py - a small circuit breaker driven by a supplied clock."""
class Breaker:
    def __init__(self, limit=3, wait=30):
        self.limit, self.wait, self.fails, self.opened = limit, wait, 0, None

    def allow(self, now):
        return self.opened is None or now - self.opened >= self.wait

    def record(self, ok, now):
        self.fails = 0 if ok else self.fails + 1
        if ok:
            self.opened = None
        elif self.fails >= self.limit:
            self.opened = now

if __name__ == "__main__":
    b = Breaker()
    for t in range(4):
        b.record(False, t)
    print(b.allow(5), b.allow(40))
