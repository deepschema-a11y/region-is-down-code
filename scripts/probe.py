"""probe.py - summarise probe results by the Region that sent them."""
def summary(results):
    out = {}
    for source, ok in results:
        good, total = out.get(source, (0, 0))
        out[source] = (good + ok, total + 1)
    return out

if __name__ == "__main__":
    print(summary([("west", True), ("west", False), ("eu", True)]))
