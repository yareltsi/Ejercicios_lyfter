def get_valid_grade(subject):
    while True:
        try:
            grade = float(input(f"Enter {subject} grade: "))

            if 0 <= grade <= 100:
                return grade

            print("Grade must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


def register_students(students):
    while True:
        try:
            quantity = int(input("How many students do you want to register? "))

            if quantity > 0:
                break

            print("Enter a number greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    for index in range(quantity):
        print(f"\nRegistering student {index + 1}")

        
        while True:
            full_name = input("Enter full name: ").strip()

            if not is_valid_name(full_name):
                print("Invalid name. Use letters only.")
                continue

            section = input("Enter section: ").strip().upper()

            if not is_valid_section(section):
                print("Invalid section. Example: 11B.")
                continue

            if student_exists(students, full_name, section):
                print("This student is already registered.")
                continue

            break


        student = {
            "full_name": full_name,
            "section": section,
            "spanish": get_valid_grade("Spanish"),
            "english": get_valid_grade("English"),
            "social_studies": get_valid_grade("Social Studies"),
            "science": get_valid_grade("Science")
        }

        students.append(student)

        print("Student registered successfully!")

def view_students(students):
    if not students:
        print("No students registered.")
        return

    print("\n===== REGISTERED STUDENTS =====")

    for student in students:
        print("------------------------------")
        print(f"Full name: {student['full_name']}")
        print(f"Section: {student['section']}")
        print(f"Spanish: {student['spanish']}")
        print(f"English: {student['english']}")
        print(f"Social Studies: {student['social_studies']}")
        print(f"Science: {student['science']}")

    print("------------------------------")


def calculate_average(student):
    total = (
        student["spanish"]
        + student["english"]
        + student["social_studies"]
        + student["science"]
    )

    return total / 4


def view_top_students(students):
    if not students:
        print("No students registered.")
        return

    sorted_students = sorted(
        students,
        key=calculate_average,
        reverse=True
    )

    print("\n===== TOP 3 STUDENTS =====")

    for position, student in enumerate(sorted_students[:3], start=1):
        average = calculate_average(student)

        print(f"\nPosition: {position}")
        print(f"Full name: {student['full_name']}")
        print(f"Section: {student['section']}")
        print(f"Average: {average:.2f}")


def view_overall_average(students):
    if not students:
        print("No students registered.")
        return

    total_average = 0

    for student in students:
        total_average += calculate_average(student)

    overall_average = total_average / len(students)

    print("\n===== OVERALL AVERAGE =====")
    print(f"Total students: {len(students)}")
    print(f"Overall average: {overall_average:.2f}")


def delete_student(students):
    if not students:
        print("No students registered.")
        return

    full_name = input("Enter student full name: ").strip()
    section = input("Enter student section: ").strip().upper()

    for student in students:
        if (
            student["full_name"].lower() == full_name.lower()
            and student["section"] == section
        ):
            confirmation = input(
                "Are you sure you want to delete this student? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                students.remove(student)
                print("Student deleted successfully.")
            else:
                print("Deletion cancelled.")

            return

    print("Student not found.")


def view_failed_students(students):
    if not students:
        print("No students registered.")
        return

    subjects = {
        "spanish": "Spanish",
        "english": "English",
        "social_studies": "Social Studies",
        "science": "Science"
    }

    found = False

    print("\n===== FAILED STUDENTS =====")

    for student in students:
        failed_subjects = []

        for key, subject in subjects.items():
            if student[key] < 60:
                failed_subjects.append(
                    f"{subject}: {student[key]}"
                )

        if failed_subjects:
            found = True

            print("------------------------------")
            print(f"Full name: {student['full_name']}")
            print(f"Section: {student['section']}")

            for subject in failed_subjects:
                print(subject)

    if not found:
        print("No failed students found.")


def is_valid_name(full_name):
    if not full_name.strip():
        return False

    for character in full_name:
        if not character.isalpha() and character != " ":
            return False

    return True


def is_valid_section(section):
    if len(section) != 3:
        return False

    return section[:2].isdigit() and section[2].isalpha()


def student_exists(students, full_name, section):
    for student in students:
        if (
            student["full_name"].lower() == full_name.lower()
            and student["section"] == section
        ):
            return True

    return False

