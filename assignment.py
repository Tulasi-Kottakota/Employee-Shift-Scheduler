from storage import load_data, save_data

ASSIGNMENTS = "assignments.json"

def assign_shift():
    employees = load_data("employees.json")
    shifts = load_data("shifts.json")
    assignments = load_data(ASSIGNMENTS)

    employee_id = input("Employee ID: ").strip().upper()
    employee = None
    for item in employees:
        if item["employee_id"] == employee_id and item["active"]:
            employee = item
            break
    if employee is None:
        print("Active employee not found.")
        return

    shift_id = input("Shift ID: ").strip().upper()
    shift = None
    for item in shifts:
        if item["shift_id"] == shift_id:
            shift = item
            break
    if shift is None:
        print("Shift not found.")
        return

    work_date = input("Date (YYYY-MM-DD): ").strip()
    from datetime import datetime
    try:
        datetime.strptime(work_date, "%Y-%m-%d")
    except ValueError:
        print("Enter date in YYYY-MM-DD format.")
        return

    for old in assignments:
        if old["employee_id"] == employee_id and old["date"] == work_date:
            old_shift = next((s for s in shifts if s["shift_id"] == old["shift_id"]), None)
            if old_shift:
                # Two shifts overlap when each starts before the other one ends.
                if shift["start_time"] < old_shift["end_time"] and old_shift["start_time"] < shift["end_time"]:
                    print("Conflict: this shift overlaps an existing assignment.")
                    return

    assignments.append({
        "employee_id": employee_id, "shift_id": shift_id, "date": work_date
    })
    save_data(ASSIGNMENTS, assignments)
    print("Shift assigned successfully.")

def view_assignments():
    assignments = load_data(ASSIGNMENTS)
    if not assignments:
        print("No shift assignments found.")
        return
    for item in assignments:
        print(item["date"], item["employee_id"], "->", item["shift_id"])
