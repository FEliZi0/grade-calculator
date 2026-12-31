courses = []

while True:
    name = input("Course name (or 'done' to finish): ")
    if name == "done":
        break
    grade = float(input("Grade (%): "))
    units = float(input("Units (e.g. 0.5): "))
    courses.append((name, grade, units))

if courses:
    total_points = sum(grade * units for name, grade, units in courses)
    total_units = sum(units for name, grade, units in courses)
    average = total_points / total_units

    print("\nYour courses:")
    for name, grade, units in courses:
        print(f"- {name}: {grade}% ({units} units)")

    print(f"\nWeighted average: {average:.1f}%")
    print(f"Highest grade: {max(grade for name, grade, units in courses)}%")
    print(f"Lowest grade: {min(grade for name, grade, units in courses)}%")
else:
    print("No courses entered.")
