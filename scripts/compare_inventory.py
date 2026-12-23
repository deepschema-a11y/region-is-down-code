"""compare_inventory.py - missing and differing keys between two listings."""
def compare(primary, replica):
    missing = sorted(set(primary) - set(replica))
    differ = sorted(k for k in set(primary) & set(replica) if primary[k] != replica[k])
    return missing, differ

if __name__ == "__main__":
    print(compare({"a": "1", "b": "2", "c": "3"}, {"a": "1", "b": "9"}))
