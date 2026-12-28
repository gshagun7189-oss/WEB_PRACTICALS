

students = []

for i in range(10):
    print("\nEnter marks for Student", i + 1)
    marks = []

    for j in range(5):
        mark = float(input(f"Enter marks for subject {j + 1}: "))
        marks.append(mark)

    students.append(marks)

highest_percentage = -1
failed_students = 0
percentages = []

print("\n----- STUDENT RESULTS -----")

for i in range(10):
    total = sum(students[i])
    percentage = total / 5
    percentages.append(percentage)

    print("\nStudent", i + 1)
    print("Total marks:", total, "/ 500")
    print("Percentage:", percentage, "%")

    if min(students[i]) >= 35:
        print("Result: PASS")
    else:
        print("Result: FAIL")
        failed_students += 1

    if percentage > highest_percentage:
        highest_percentage = percentage

print("\nHighest percentage:", highest_percentage, "%")
print("Student(s) with the highest percentage:")

for i in range(10):
    if percentages[i] == highest_percentage:
        print("Student", i + 1)

print("Number of failed students:", failed_students)
