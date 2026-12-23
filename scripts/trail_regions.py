"""trail_regions.py - count CloudTrail records by Region and service."""
import collections, json, sys

def count(records):
    return collections.Counter((r.get("awsRegion"), r.get("eventSource")) for r in records)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as fh:
            data = json.load(fh)["Records"]
    else:
        data = [{"awsRegion": "us-east-1", "eventSource": "sts.amazonaws.com"}] * 3
    for key, n in count(data).most_common(10):
        print(n, *key)
