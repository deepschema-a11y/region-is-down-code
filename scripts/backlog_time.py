"""backlog_time.py - minutes to drain a queue after recovery."""
def minutes(backlog, process_per_min, arrive_per_min):
    spare = process_per_min - arrive_per_min
    return None if spare <= 0 else round(backlog / spare)

if __name__ == "__main__":
    print(minutes(120000, 3000, 1800))
