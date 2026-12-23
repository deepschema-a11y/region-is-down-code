"""foreign_arns.py - find ARNs in a config that point outside its Region."""
import re

ARN = re.compile(r"arn:aws[\w-]*:[\w-]+:([a-z]{2}-[a-z]+-\d):")

def foreign(text, home):
    return sorted({m.group(0) for m in ARN.finditer(text) if m.group(1) != home})

if __name__ == "__main__":
    sample = "arn:aws:sqs:us-east-1:111122223333:jobs arn:aws:sqs:us-west-2:111122223333:jobs"
    print(foreign(sample, "us-west-2"))
