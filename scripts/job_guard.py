"""job_guard.py - scheduled jobs run only in the active Region."""
def should_run(my_region, active_region, done_runs, run_id):
    return my_region == active_region and run_id not in done_runs

if __name__ == "__main__":
    print(should_run("us-west-2", "us-east-1", set(), "2026-12"))
    print(should_run("us-west-2", "us-west-2", {"2026-12"}, "2026-12"))
