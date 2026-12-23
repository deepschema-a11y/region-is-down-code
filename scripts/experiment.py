"""experiment.py - compare observed results with the hypothesis."""
def judge(expected, observed):
    return {k: ("pass" if observed.get(k) is not None and observed[k] <= limit else "fail")
            for k, limit in expected.items()}

if __name__ == "__main__":
    print(judge({"alarm_min": 5, "recovery_min": 30}, {"alarm_min": 3, "recovery_min": 52}))
