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
