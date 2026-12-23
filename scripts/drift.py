"""drift.py - settings that differ between two Regions, ignoring expected ones."""
def differences(a, b, expected=("DesiredCount", "VpcCidr")):
    keys = sorted(set(a) | set(b))
    return {k: (a.get(k), b.get(k)) for k in keys if k not in expected and a.get(k) != b.get(k)}

if __name__ == "__main__":
    print(differences({"Engine": "16.4", "DesiredCount": 9}, {"Engine": "16.1", "DesiredCount": 3}))
