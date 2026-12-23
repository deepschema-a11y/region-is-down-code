"""drill_record.py - write a drill record as JSON."""
import json

def record(date, scenario, rto_target, rto_actual):
    return {"date": date, "scenario": scenario, "rto_target_min": rto_target,
            "rto_actual_min": rto_actual, "met": rto_actual <= rto_target}

if __name__ == "__main__":
    print(json.dumps(record("2026-12-05", "region loss", 60, 41)))
