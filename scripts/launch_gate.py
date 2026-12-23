"""launch_gate.py - what a new service still needs."""
REQUIRED = ("tier", "standby_plan", "data_copy", "alarm", "runbook")

def missing(service):
    return [k for k in REQUIRED if not service.get(k)]

if __name__ == "__main__":
    print(missing({"tier": 1, "alarm": True}))
