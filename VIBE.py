#LD McCoy
#CIS261
#WK10 VIBE Coding

# VIBE coding: GitHub Copilot generated the calculator using a list of dictionaries.
# Codex asked Copilot to simplify input and tested both save options in Codespaces.

import sys


FILE_NAME = "student_grades.txt"


# Copilot helped with single-key menu input on Windows and Linux.
def get_menu_choice():
    prompt = "Choose 1-5, or press ESC to save and exit: "
    if not sys.stdin.isatty():
        try:
            choice = input(prompt).strip()
        except EOFError:
            return None
    elif sys.platform == "win32":
        import msvcrt

        print(prompt, end="", flush=True)
        choice = msvcrt.getwch()
        print()
    else:
        import termios
        import tty

        print(prompt, end="", flush=True)
        file_descriptor = sys.stdin.fileno()
        old_settings = termios.tcgetattr(file_descriptor)
        try:
            tty.setcbreak(file_descriptor)
            choice = sys.stdin.read(1)
        finally:
            termios.tcsetattr(file_descriptor, termios.TCSADRAIN, old_settings)
        print()
    return None if choice == "\x1b" else choice


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def make_student(name, student_id, scores):
    average = sum(scores) / 3
    return {
        "name": name,
        "id": student_id,
        "test1": scores[0],
        "test2": scores[1],
        "test3": scores[2],
        "average": average,
        "grade": calculate_grade(average),
    }


def add_student(students):
    name = input("Student name: ").strip()
    student_id = input("Student ID: ").strip()
    while not name or not student_id or "|" in name or "|" in student_id:
        print("Enter a name and ID; do not use the | character.")
        name = input("Student name: ").strip()
        student_id = input("Student ID: ").strip()

    scores = []
    for number in range(1, 4):
        while True:
            try:
                score = float(input(f"Test {number} score (0-100): "))
            except ValueError:
                print("Please enter a number.")
                continue
            if 0 <= score <= 100:
                scores.append(score)
                break
            print("Score must be between 0 and 100.")

    students.append(make_student(name, student_id, scores))
    print(f"Added {name}.")


def display_students(students):
    if not students:
        print("No student records to display.")
        return

    print(f"{'Name':<20} {'ID':<12} {'Test 1':>8} {'Test 2':>8} "
          f"{'Test 3':>8} {'Average':>8} {'Grade':>6}")
    for student in students:
        print(f"{student['name']:<20} {student['id']:<12} "
              f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
              f"{student['test3']:>8.2f} {student['average']:>8.2f} "
              f"{student['grade']:>6}")


def search_students(students):
    name = input("Enter a name to search for: ").strip().casefold()
    matches = [student for student in students
               if name in student["name"].casefold()]
    if matches:
        display_students(matches)
    else:
        print("No matching students found.")


def display_statistics(students):
    if not students:
        print("No student records for class statistics.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    average = sum(student["average"] for student in students) / len(students)
    print(f"Highest average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest average: {lowest['average']:.2f} ({lowest['name']})")
    print(f"Class average: {average:.2f}")


def save_students(students):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Could not save student records: {error}")
        return False
    return True


def load_students():
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                try:
                    name, student_id, test1, test2, test3, _, _ = line.strip().split("|")
                    scores = [float(test1), float(test2), float(test3)]
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                if any(not 0 <= score <= 100 for score in scores):
                    print(f"Skipping out-of-range scores on line {line_number}.")
                    continue

                students.append(make_student(name, student_id, scores))
    except FileNotFoundError:
        print("No saved student records found.")
    except OSError as error:
        print(f"Could not load student records: {error}")
    return students


def main():
    students = load_students()
    while True:
        print("\nStudent Grade Calculator")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Students")
        print("4. Class Statistics")
        print("5. Save and Exit")

        choice = get_menu_choice()
        if choice in (None, "5"):
            if save_students(students):
                print("Student records saved. Goodbye!")
                break
        elif choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            display_statistics(students)
        else:
            print("Please choose an option from 1 to 5.")


if __name__ == "__main__":
    main()
