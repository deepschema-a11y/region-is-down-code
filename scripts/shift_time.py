"""shift_time.py - rough worst case before clients move."""
def seconds(check_interval, failures, ttl, connection_life):
    return check_interval * failures + max(ttl, connection_life)

if __name__ == "__main__":
    print(seconds(30, 3, 60, 0), seconds(10, 3, 60, 900))
