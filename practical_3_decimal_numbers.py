

numbers = []

for i in range(10):
    value = float(input(f"Enter decimal number {i + 1}: "))
    numbers.append(value)

total = 0

for value in numbers:
    total += value

average = total / len(numbers)

print("\nSum:", total)
print("Average:", average)
print("Largest value:", max(numbers))
print("Smallest value:", min(numbers))
