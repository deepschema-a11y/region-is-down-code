"""lag_report.py - compare replication lag samples with the recovery point."""
def report(samples, rpo_seconds):
    ordered = sorted(samples)
    p99 = ordered[min(len(ordered) - 1, int(0.99 * len(ordered)))]
    breaches = sum(s > rpo_seconds for s in samples)
    return p99, max(samples), breaches

if __name__ == "__main__":
    samples = [1, 1, 2, 1, 3, 2, 1, 40, 2, 1]
    print(report(samples, rpo_seconds=30))
