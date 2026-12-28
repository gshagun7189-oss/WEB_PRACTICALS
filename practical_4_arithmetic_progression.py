
first_term = 2
common_difference = 2
number_of_terms = 10

total = 0

print("Arithmetic progression:")

for i in range(number_of_terms):
    term = first_term + i * common_difference
    print(term)
    total += term

print("Sum of AP:", total)
