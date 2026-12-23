"""deny_region.py - build a test policy that denies calls to one Region."""
import json

def policy(region):
    return {"Version": "2012-10-17", "Statement": [{
        "Effect": "Deny", "Action": "*", "Resource": "*",
        "Condition": {"StringEquals": {"aws:RequestedRegion": region}}}]}

if __name__ == "__main__":
    print(json.dumps(policy("us-east-1"), indent=2))
