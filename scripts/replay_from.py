"""replay_from.py - start time for standby consumers, with overlap."""
def start_time(last_processed, lag_seconds, margin=60):
    return last_processed - lag_seconds - margin

if __name__ == "__main__":
    print(start_time(last_processed=10_000, lag_seconds=25))
