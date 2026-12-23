"""breakglass_alarm.py - pick emergency role use out of CloudTrail records."""
def uses(records, role="BreakGlass"):
    return [r for r in records
            if role in r.get("requestParameters", {}).get("roleArn", "")]

if __name__ == "__main__":
    sample = [{"requestParameters": {"roleArn": "arn:aws:iam::1:role/BreakGlass"}}, {"requestParameters": {}}]
    print(len(uses(sample)))
