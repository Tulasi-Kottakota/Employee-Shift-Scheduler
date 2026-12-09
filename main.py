from employee import register_employee, view_employees, change_employee_status
from shift import create_shift, view_shifts
from assignment import assign_shift, view_assignments
from attendance import check_in, check_out, view_attendance
from reports import employee_schedule, attendance_report

def show_menu():
    print("\n===== EMPLOYEE SHIFT SCHEDULER =====")
    print("1. Register employee")
    print("2. View employees")
    print("3. Activate / deactivate employee")
    print("4. Create shift")
    print("5. View shifts")
    print("6. Assign shift to employee")
    print("7. View shift assignments")
    print("8. Employee check-in")
    print("9. Employee check-out")
    print("10. View attendance")
    print("11. View employee schedule")
    print("12. Attendance report")
    print("0. Exit")

def main():
    actions = {
        "1": register_employee, "2": view_employees,
        "3": change_employee_status, "4": create_shift,
        "5": view_shifts, "6": assign_shift,
        "7": view_assignments, "8": check_in,
        "9": check_out, "10": view_attendance,
        "11": employee_schedule, "12": attendance_report
    }
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            print("Thank you. Goodbye!")
            break
        action = actions.get(choice)
        if action:
            try:
                action()
            except (ValueError, KeyError) as error:
                print("Error:", error)
        else:
            print("Invalid choice. Please select a menu number.")

if __name__ == "__main__":
    main()
