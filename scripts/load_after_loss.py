"""load_after_loss.py - share of capacity used when one of N Regions is lost."""
def after_loss(regions, used_each):
    return used_each * regions / (regions - 1)

if __name__ == "__main__":
    for used in (0.3, 0.5, 0.7):
        print(used, "->", round(after_loss(2, used), 2))
