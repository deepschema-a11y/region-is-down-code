"""prescale.py - desired count before traffic moves."""
import math

def desired(peak_rps, per_instance_rps, share_now, share_after):
    now = math.ceil(peak_rps * share_now / per_instance_rps)
    after = math.ceil(peak_rps * share_after / per_instance_rps * 1.2)
    return now, after

if __name__ == "__main__":
    print(desired(900, 100, 0.1, 1.0))
