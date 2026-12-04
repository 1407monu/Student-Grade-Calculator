# Student Grade Calculator
# Beginner Python mini project

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def main():
    print("===== STUDENT GRADE CALCULATOR =====")
    student_name = input("Enter student name: ").strip()

    if not student_name:
        student_name = "Student"

    marks = []
    subjects = ["English", "Mathematics", "Science", "Computer Science", "Social Studies"]

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter {subject} mark (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Mark must be between 0 and 100. Try again.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)
    passed = all(mark >= 35 for mark in marks)

    print("\n===== RESULT =====")
    print("Student:", student_name)
    for subject, mark in zip(subjects, marks):
        print(f"{subject}: {mark:g}")
    print(f"Total: {total:g} / 500")
    print(f"Average: {average:.2f}%")
    print("Grade:", grade)
    print("Result:", "PASS" if passed else "FAIL")


if __name__ == "__main__":
    main()
