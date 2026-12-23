"""ramp.py - traffic percentages for a gradual shift."""
def ramp(start=5, factor=2):
    value, steps = start, []
    while value < 100:
        steps.append(value)
        value *= factor
    return steps + [100]

if __name__ == "__main__":
    print(ramp())
