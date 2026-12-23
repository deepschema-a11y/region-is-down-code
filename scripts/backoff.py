"""backoff.py - full jitter backoff with a cap."""
import random

def delay(attempt, base=0.2, cap=20.0, rng=random.random):
    return rng() * min(cap, base * 2 ** attempt)

if __name__ == "__main__":
    for attempt in range(6):
        print(attempt, round(delay(attempt, rng=lambda: 1.0), 2))
