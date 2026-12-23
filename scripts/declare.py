"""declare.py - should the decision call start now."""
def start_call(minutes_failing, error_ratio, provider_event):
    if error_ratio >= 0.5 and minutes_failing >= 5:
        return True
    return provider_event and error_ratio >= 0.05 and minutes_failing >= 15

if __name__ == "__main__":
    print(start_call(6, 0.8, False), start_call(10, 0.1, True), start_call(20, 0.1, True))
