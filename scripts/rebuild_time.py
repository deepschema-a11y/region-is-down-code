"""rebuild_time.py - hours to rebuild an index at a measured rate."""
def hours(documents, per_second):
    return round(documents / per_second / 3600, 1)

if __name__ == "__main__":
    print(hours(80_000_000, 3000))
