import csv

FILE_NAME = "students.csv"

FIELD_NAMES = [
    "full_name",
    "section",
    "spanish",
    "english",
    "social_studies",
    "science"
]


def export_students(students):
    if not students:
        print("No students to export.")
        return

    try:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)

            writer.writeheader()
            writer.writerows(students)

        print("Students exported successfully!")

    except OSError:
        print("Error exporting students.")


def import_students(students):
    try:
        imported_students = []

        with open(FILE_NAME, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                student = {
                    "full_name": row["full_name"],
                    "section": row["section"],
                    "spanish": float(row["spanish"]),
                    "english": float(row["english"]),
                    "social_studies": float(row["social_studies"]),
                    "science": float(row["science"])
                }

                imported_students.append(student)

        students.clear()
        students.extend(imported_students)

        print("Students imported successfully!")
        print(f"Total students imported: {len(students)}")

    except FileNotFoundError:
        print("No previously exported CSV file was found.")

    except (OSError, ValueError, KeyError):
        print("Error importing students.")
