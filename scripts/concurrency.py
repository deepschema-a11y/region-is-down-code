"""concurrency.py - Lambda concurrency needed from rate and duration."""
import math

def needed(requests_per_second, average_seconds, headroom=1.5):
    return math.ceil(requests_per_second * average_seconds * headroom)

if __name__ == "__main__":
    print(needed(400, 0.35), needed(400, 2.0))
