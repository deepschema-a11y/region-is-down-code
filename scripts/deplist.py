"""deplist.py - print dependencies that would stop a critical user action."""
DEPS = [
    ("DynamoDB", "us-east-1", "view invoice"),
    ("SES", "us-east-1", "send reminder"),
    ("Payment provider", "external", "pay invoice"),
]

def blockers(region, critical, deps=DEPS):
    return [name for name, where, action in deps if where == region and action in critical]

if __name__ == "__main__":
    print(blockers("us-east-1", {"view invoice", "pay invoice"}))
