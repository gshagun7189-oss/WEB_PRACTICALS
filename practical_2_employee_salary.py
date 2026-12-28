

salaries = []

for i in range(10):
    salary = float(input(f"Enter salary of employee {i + 1}: "))
    salaries.append(salary)

average = sum(salaries) / len(salaries)

print("\nAverage salary:", average)
print("Employees earning more than the average:")

for i in range(10):
    if salaries[i] > average:
        print("Employee", i + 1, "- Salary:", salaries[i])
