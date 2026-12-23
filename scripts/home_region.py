"""home_region.py - stable home Region for a customer."""
import hashlib

def home(customer_id, regions=("us-east-1", "us-west-2")):
    digest = hashlib.sha256(customer_id.encode()).digest()
    return regions[digest[0] % len(regions)]

if __name__ == "__main__":
    for c in ("acme", "birch", "cedar", "delta"):
        print(c, home(c))
