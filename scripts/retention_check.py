"""retention_check.py - backup plans lacking a cross-Region copy."""
def lacking(plans, home):
    return [p["name"] for p in plans
            if not any(dest != home for dest in p.get("copy_to", []))]

if __name__ == "__main__":
    plans = [{"name": "db", "copy_to": ["us-west-2"]}, {"name": "files"}]
    print(lacking(plans, "us-east-1"))
