"""waf_diff.py - rule names present in one Region only."""
def only_in(a, b):
    return {"primary_only": sorted(set(a) - set(b)), "standby_only": sorted(set(b) - set(a))}

if __name__ == "__main__":
    print(only_in(["rate", "geo", "partner-allow"], ["rate", "geo"]))
