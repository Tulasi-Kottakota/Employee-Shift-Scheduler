from datetime import datetime
from storage import load_data

def employee_schedule():
    employee_id = input("Employee ID: ").strip().upper()
    assignments = load_data("assignments.json")
    shifts = load_data("shifts.json")
    found = False
    for assignment in assignments:
        if assignment["employee_id"] == employee_id:
            shift = next((s for s in shifts if s["shift_id"] == assignment["shift_id"]), None)
            if shift:
                print(assignment["date"], shift["shift_name"],
                      shift["start_time"], "to", shift["end_time"])
                found = True
    if not found:
        print("No schedule found for this employee.")

def attendance_report():
    records = load_data("attendance.json")
    if not records:
        print("No attendance records found.")
        return
    total_hours = 0
    missing = 0
    for record in records:
        if not record["check_out"]:
            missing += 1
            print(record["employee_id"], record["date"], "- Missing check-out")
        else:
            start = datetime.strptime(record["check_in"], "%H:%M")
            end = datetime.strptime(record["check_out"], "%H:%M")
            hours = (end - start).seconds / 3600
            total_hours += hours
            print(record["employee_id"], record["date"], "-", round(hours, 2), "hours")
    print("Total recorded hours:", round(total_hours, 2))
    print("Missing check-outs:", missing)
