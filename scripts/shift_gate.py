"""shift_gate.py - continue, hold or roll back a traffic shift."""
def decide(error_ratio, latency_ms, base_latency_ms):
    if error_ratio > 0.02:
        return "roll back"
    if latency_ms > base_latency_ms * 1.5:
        return "hold"
    return "continue"

if __name__ == "__main__":
    print(decide(0.001, 210, 180), decide(0.05, 200, 180), decide(0.001, 400, 180))
