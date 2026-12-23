"""timings.py - elapsed minutes between drill milestones."""
def elapsed(marks):
    ordered = list(marks.items())
    return {b: t2 - t1 for (_, t1), (b, t2) in zip(ordered, ordered[1:])}

if __name__ == "__main__":
    print(elapsed({"failure": 0, "detected": 4, "decided": 19, "promoted": 27, "serving": 41}))
