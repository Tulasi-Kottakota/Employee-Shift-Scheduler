from storage import load_data, save_data

FILE = "employees.json"

def register_employee():
    employees = load_data(FILE)
    employee_id = input("Employee ID: ").strip().upper()
    if not employee_id:
        print("Employee ID cannot be empty.")
        return
    for employee in employees:
        if employee["employee_id"] == employee_id:
            print("This employee ID already exists.")
            return

    name = input("Employee name: ").strip()
    age = int(input("Age: "))
    department = input("Department: ").strip()
    if not name or age <= 0 or not department:
        print("Enter valid employee details.")
        return

    employees.append({
        "employee_id": employee_id, "name": name,
        "age": age, "department": department, "active": True
    })
    save_data(FILE, employees)
    print("Employee registered successfully.")

def view_employees():
    employees = load_data(FILE)
    if not employees:
        print("No employees registered.")
        return
    for employee in employees:
        status = "Active" if employee["active"] else "Inactive"
        print(employee["employee_id"], employee["name"],
              employee["age"], employee["department"], status)

def change_employee_status():
    employees = load_data(FILE)
    employee_id = input("Employee ID: ").strip().upper()
    for employee in employees:
        if employee["employee_id"] == employee_id:
            employee["active"] = not employee["active"]
            save_data(FILE, employees)
            print("Employee status updated.")
            return
    print("Employee not found.")
