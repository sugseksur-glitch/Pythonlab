students = []


def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    name = input("Student name (or press Enter to cancel): ").strip()
    if not name:
        print("Name cannot be blank. No student added.")
        return

    while True:
        mark_text = input("Mark (0–100): ").strip()

        if not mark_text:
            print("Mark cannot be blank. No student added.")
            return

        try:
            mark = float(mark_text)
        except ValueError:
            print("Please enter a number.")
            continue

        if not 0 <= mark <= 100:
            print("Mark must be between 0 and 100.")
            continue

        students.append({
            "name": name,
            "mark": mark,
            "grade": get_grade(mark),
        })
        print(f"Added {name}.")
        return


def show_results():
    if not students:
        print("No student records yet. Add a student first.")
        return

    print(f"\n{'Name':<12}{'Mark':>6}{'Grade':>8}")
    for student in students:
        mark = f"{student['mark']:g}"
        print(f"{student['name']:<12}{mark:>6}{student['grade']:>8}")

    marks = [student["mark"] for student in students]
    print(
        f"\nAverage: {sum(marks) / len(marks):.1f}"
        f"    Highest: {max(marks):g}"
        f"    Lowest: {min(marks):g}"
    )


def main():
    while True:
        print("\nGrade Manager")
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
