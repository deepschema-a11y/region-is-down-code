"""second_region_case.py - rough yearly comparison of outage cost and standby cost."""
def compare(hour_cost, hours_down_year, hours_with_dr, dr_cost_year):
    saved = hour_cost * (hours_down_year - hours_with_dr)
    return saved, saved - dr_cost_year

if __name__ == "__main__":
    print(compare(8000, 10, 1, 140000))
    print(compare(30000, 10, 1, 140000))
