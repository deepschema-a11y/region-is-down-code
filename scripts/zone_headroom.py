"""zone_headroom.py - instances to run so one lost zone needs no launches."""
import math

def per_zone(needed, zones):
    return math.ceil(needed / (zones - 1))

if __name__ == "__main__":
    for zones in (2, 3, 4):
        n = per_zone(6, zones)
        print(zones, "zones:", n, "each,", n * zones, "total")
