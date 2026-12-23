"""protect.py - which automations to pause when launches are failing."""
RISKY = ("instance refresh", "rolling deploy", "spot replacement", "nightly recycle")

def pause(launch_error_ratio, running):
    return [a for a in running if a in RISKY] if launch_error_ratio > 0.2 else []

if __name__ == "__main__":
    print(pause(0.6, ["rolling deploy", "reports", "nightly recycle"]))
