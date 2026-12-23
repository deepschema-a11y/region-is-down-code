"""incident_log.py - append timestamped entries."""
import datetime

def entry(who, text, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    return f"{now:%H:%M}Z {who}: {text}"

if __name__ == "__main__":
    print(entry("Dana", "Declared regional incident"))
