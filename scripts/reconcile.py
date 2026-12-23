"""reconcile.py - records that exist only on the old primary."""
def orphans(old_rows, new_ids, since):
    return [r for r in old_rows if r["at"] >= since and r["id"] not in new_ids]

if __name__ == "__main__":
    old = [{"id": 1, "at": 100}, {"id": 2, "at": 205}]
    print(orphans(old, {1}, since=200))
