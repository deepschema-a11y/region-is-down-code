"""deploy_gate.py - may the next Region be deployed."""
def proceed(error_ratio, minutes_watched, incident_open):
    return not incident_open and minutes_watched >= 30 and error_ratio < 0.01

if __name__ == "__main__":
    print(proceed(0.002, 45, False), proceed(0.002, 45, True))
