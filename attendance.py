from datetime import datetime
from storage import load_data, save_data

FILE = "attendance.json"

def check_in():
    employees = load_data("employees.json")
    assignments = load_data("assignments.json")
    records = load_data(FILE)
    employee_id = input("Employee ID: ").strip().upper()
    work_date = input("Date (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(work_date, "%Y-%m-%d")
    except ValueError:
        print("Enter date in YYYY-MM-DD format.")
        return

    active_employee = any(e["employee_id"] == employee_id and e["active"] for e in employees)
    assigned = any(a["employee_id"] == employee_id and a["date"] == work_date for a in assignments)
    if not active_employee or not assigned:
        print("An active employee with a shift assignment for this date is required.")
        return
    for record in records:
        if record["employee_id"] == employee_id and record["date"] == work_date:
            print("Attendance already exists for this date.")
            return

    check_in_time = input("Check-in time (HH:MM): ").strip()
    try:
        datetime.strptime(check_in_time, "%H:%M")
    except ValueError:
        print("Enter time in HH:MM format.")
        return
    records.append({
        "employee_id": employee_id, "date": work_date,
        "check_in": check_in_time, "check_out": ""
    })
    save_data(FILE, records)
    print("Check-in recorded.")

def check_out():
    records = load_data(FILE)
    employee_id = input("Employee ID: ").strip().upper()
    work_date = input("Date (YYYY-MM-DD): ").strip()
    for record in records:
        if record["employee_id"] == employee_id and record["date"] == work_date:
            if record["check_out"]:
                print("Check-out is already recorded.")
                return
            check_out_time = input("Check-out time (HH:MM): ").strip()
            try:
                out_time = datetime.strptime(check_out_time, "%H:%M")
                in_time = datetime.strptime(record["check_in"], "%H:%M")
            except ValueError:
                print("Enter time in HH:MM format.")
                return
            if out_time <= in_time:
                print("Check-out must be later than check-in.")
                return
            record["check_out"] = check_out_time
            save_data(FILE, records)
            print("Check-out recorded.")
            return
    print("Attendance record not found. Check in first.")

def view_attendance():
    records = load_data(FILE)
    if not records:
        print("No attendance records found.")
        return
    for record in records:
        print(record["date"], record["employee_id"],
              "In:", record["check_in"],
              "Out:", record["check_out"] or "Missing")
