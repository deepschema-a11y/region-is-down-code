"""status_text.py - a plain update from facts."""
def update(time, affected, working, next_time):
    return (f"{time}: {affected} is unavailable. {working} still works. "
            f"Next update by {next_time}.")

if __name__ == "__main__":
    print(update("03:40 ET", "Invoice creation", "Viewing invoices", "04:10 ET"))
