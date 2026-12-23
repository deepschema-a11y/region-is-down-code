"""runplan.py - run ordered steps, skip those already done, stop on failure."""
def run(steps, done, log=print):
    for name, action in steps:
        if name in done:
            log("skip " + name)
            continue
        if not action():
            log("stop at " + name)
            return False
        done.add(name)
        log("done " + name)
    return True

if __name__ == "__main__":
    state = set()
    run([("fence", lambda: True), ("promote", lambda: False), ("shift", lambda: True)], state)
    run([("fence", lambda: True), ("promote", lambda: True), ("shift", lambda: True)], state)
