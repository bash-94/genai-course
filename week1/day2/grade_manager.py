"""Student Grade Manager - Week 1 Day 2"""

# A list of dictionaries: it keeps the order students were added in,
# and it allows two students with the same name (a dict keyed by name would
# silently overwrite the first Priya with the second one).
students = []


def get_grade(mark):
    """Turn a mark (0-100) into a grade. Boundaries are inclusive."""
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
    """Ask for a name and a mark, and store them only if both are valid."""
    name = input("Student name: ").strip()
    if name == "":
        print("Name cannot be empty. Student not added.")
        return

    try:
        mark = int(input("Mark (0-100): "))
    except ValueError:
        print("Please enter a whole number. Student not added.")
        return

    if mark < 0 or mark > 100:
        print("Mark must be between 0 and 100. Student not added.")
        return

    if any(s["name"].lower() == name.lower() for s in students):
        print(f"Note: there is already a student called {name}. Keeping both.")

    students.append({"name": name, "mark": mark})
    print(f"Added {name}: {mark} -> {get_grade(mark)}")


def show_results():
    """Print the table, then the average, highest and lowest mark."""
    if len(students) == 0:
        print("No students yet. Add one first.")
        return

    width = max(12, max(len(s["name"]) for s in students) + 2)
    print()
    print(f"{'Name':<{width}}{'Mark':>4}   {'Grade':<5}")
    for s in students:
        print(f"{s['name']:<{width}}{s['mark']:>4}   {get_grade(s['mark']):^5}")

    marks = [s["mark"] for s in students]
    average = sum(marks) / len(marks)
    print(f"Average: {average:.1f}    Highest: {max(marks)}    Lowest: {min(marks)}")


def main():
    while True:
        print("\n1. Add student   2. Show results   3. Quit")
        choice = input("Choose 1, 2 or 3: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Please type 1, 2 or 3.")


if __name__ == "__main__":
    main()
