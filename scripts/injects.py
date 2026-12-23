"""injects.py - release scenario facts by elapsed minute."""
SCRIPT = [(0, "Error rate 30%"), (10, "Provider posts regional event"), (20, "SSO login fails")]

def due(minute, script=SCRIPT):
    return [text for at, text in script if at <= minute]

if __name__ == "__main__":
    print(due(12))
