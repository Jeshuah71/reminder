import json
from datetime import datetime
import os

DATA_FILE = "events.json"

def load_events():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []

def save_events(events):
    with open(DATA_FILE, "w") as file:
        json.dump(events, file, indent=4)

def add_event():
    name = input("Enter event name: ")
    date_str = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print("⚠ Invalid date format. Use YYYY-MM-DD.")
        return
    
    events = load_events()
    events.append({"name": name, "date": date_str})
    save_events(events)
    print("✅ Event added!")

def view_events():
    events = load_events()
    if not events:
        print("No events found.")
        return

    today = datetime.now().date()
    print("\n📅 Upcoming Events:")
    for e in sorted(events, key=lambda x: x["date"]):
        event_date = datetime.strptime(e["date"], "%Y-%m-%d").date()
        days_left = (event_date - today).days
        print(f"{e['name']} - {e['date']} ({days_left} days left)")

if __name__ == "__main__":
    while True:
        print("\n📌 Event Reminder")
        print("1. Add Event")
        print("2. View Events")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_event()
        elif choice == "2":
            view_events()
        elif choice == "3":
            break
        else:
            print("Invalid option. Try again.")
