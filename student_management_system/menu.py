from actions import (
    register_students,
    view_students,
    view_top_students,
    view_overall_average,
    delete_student,
    view_failed_students
)
from data import export_students, import_students


def show_menu():
    print("\n====================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("           LYFTER INSTITUTE")
    print("====================================")
    print("1. Register students")
    print("2. View all students")
    print("3. View top 3 students")
    print("4. View overall average")
    print("5. Export students to CSV")
    print("6. Import students from CSV")
    print("7. Delete a student")
    print("8. View failed students")
    print("0. Exit")
    print("====================================")


def get_menu_option():
    while True:
        try:
            option = int(input("Enter your option: "))

            if 0 <= option <= 8:
                return option

            print("Invalid option. Please try again.")

        except ValueError:
            print("Please enter a valid number.")


def run_menu(students):
    while True:
        show_menu()
        option = get_menu_option()

        if option == 1:
            register_students(students)

        elif option == 2:
            view_students(students)

        elif option == 3:
            view_top_students(students)

        elif option == 4:
            view_overall_average(students)

        elif option == 5:
            export_students(students)

        elif option == 6:
            import_students(students)

        elif option == 7:
            delete_student(students)

        elif option == 8:
            view_failed_students(students)

        elif option == 0:
            print("Thank you for using the system!")
            break

        input("\nPress Enter to continue...")

