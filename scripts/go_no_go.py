"""go_no_go.py - a plain recommendation from three answers."""
def advise(path_failing, fix_expected_in_rto, standby_ready):
    if not path_failing or fix_expected_in_rto:
        return "stay and watch"
    return "fail over" if standby_ready else "degrade and prepare standby"

if __name__ == "__main__":
    print(advise(True, False, True))
    print(advise(True, False, False))
