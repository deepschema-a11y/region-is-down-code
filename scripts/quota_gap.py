"""quota_gap.py - compare what the standby needs with what it is allowed."""
def gaps(needed, allowed):
    return {k: (v, allowed.get(k, 0)) for k, v in needed.items() if v > allowed.get(k, 0)}

if __name__ == "__main__":
    needed = {"standard vCPUs": 320, "elastic IPs": 6, "concurrent Lambda": 2000}
    allowed = {"standard vCPUs": 64, "elastic IPs": 5, "concurrent Lambda": 1000}
    for name, (want, have) in gaps(needed, allowed).items():
        print(f"{name}: need {want}, allowed {have}")
