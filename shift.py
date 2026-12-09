from datetime import datetime
from storage import load_data, save_data

FILE = "shifts.json"

def valid_time(value):
    try:
        datetime.strptime(value, "%H:%M")
        return True
    except ValueError:
        return False

def create_shift():
    shifts = load_data(FILE)
    shift_id = input("Shift ID: ").strip().upper()
    for shift in shifts:
        if shift["shift_id"] == shift_id:
            print("This shift ID already exists.")
            return

    shift_name = input("Shift name: ").strip()
    start_time = input("Start time (HH:MM): ").strip()
    end_time = input("End time (HH:MM): ").strip()
    if not shift_name or not valid_time(start_time) or not valid_time(end_time):
        print("Enter a name and valid times in HH:MM format.")
        return
    if start_time >= end_time:
        print("End time must be later than start time. Overnight shifts are not supported.")
        return

    shifts.append({
        "shift_id": shift_id, "shift_name": shift_name,
        "start_time": start_time, "end_time": end_time
    })
    save_data(FILE, shifts)
    print("Shift created successfully.")

def view_shifts():
    shifts = load_data(FILE)
    if not shifts:
        print("No shifts created.")
        return
    for shift in shifts:
        print(shift["shift_id"], shift["shift_name"],
              shift["start_time"], "to", shift["end_time"])
