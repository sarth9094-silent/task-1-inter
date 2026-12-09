def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


print("===== Student Grade Analyzer =====")

name = input("Enter student name: ")

subjects = ["English", "Maths", "Python", "Science", "Computer"]
marks = {}

for subject in subjects:
    while True:
        try:
            score = float(input(f"Enter marks for {subject}: "))

            if 0 <= score <= 100:
                marks[subject] = score
                break
            else:
                print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

total = sum(marks.values())
average = total / len(subjects)

result = "Pass" if min(marks.values()) >= 40 else "Fail"
grade = calculate_grade(average) if result == "Pass" else "F"

highest = max(marks, key=marks.get)
lowest = min(marks, key=marks.get)

print("\n========== STUDENT REPORT ==========")
print("Student Name:", name)

for subject, score in marks.items():
    print(f"{subject}: {score}")

print("------------------------------------")
print(f"Total Marks: {total}/500")
print(f"Percentage: {average:.2f}%")
print("Grade:", grade)
print("Result:", result)
print("Best Subject:", highest)
print("Weakest Subject:", lowest)
print("====================================")