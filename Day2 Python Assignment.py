
students = []

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"


while True:
    try:
        count = int(input("Enter number of students: "))

        if count > 0:
            break
        else:
            print("Enter a positive number.")

    except ValueError:
        print("Please enter a valid integer.")


for i in range(count):
    print(f"\nStudent {i + 1}")

    name = input("Enter student name: ").strip()

    while not name:
        name = input("Name cannot be empty. Enter name: ").strip()

    while True:
        try:
            marks = float(input("Enter marks (0-100): "))

            if 0 <= marks <= 100:
                break
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter valid marks.")

    grade = calculate_grade(marks)

    if marks >= 60:
        result = "Pass"
    else:
        result = "Fail"

    students.append({
        "Name": name,
        "Marks": marks,
        "Grade": grade,
        "Result": result
    })


print("\n========== STUDENT GRADE REPORT ==========")
print(f"{'Name':<15}{'Marks':<10}{'Grade':<10}{'Result':<10}")
print("-" * 45)

for student in students:
    print(f"{student['Name']:<15}"
          f"{student['Marks']:<10}"
          f"{student['Grade']:<10}"
          f"{student['Result']:<10}")

print("-" * 45)


passed = sum(1 for s in students if s["Result"] == "Pass")
failed = len(students) - passed

total_marks = sum(s["Marks"] for s in students)
average = total_marks / len(students)

highest = max(students, key=lambda s: s["Marks"])
lowest = min(students, key=lambda s: s["Marks"])


print("\n========== CLASS SUMMARY ==========")
print("Total Students :", len(students))
print("Passed Students:", passed)
print("Failed Students:", failed)