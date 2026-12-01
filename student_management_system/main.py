
from menu import show_menu, get_menu_option
from actions import (
    register_students,
    view_students,
    view_top_students,
    view_overall_average,
    delete_student,
    view_failed_students
)
from data import export_students, import_students


def main():
    students = []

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


if __name__ == "__main__":
    main()

