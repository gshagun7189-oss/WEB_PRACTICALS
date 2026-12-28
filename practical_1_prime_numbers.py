

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

count = 0
total = 0

print("Prime numbers in the given range:")

for number in range(start, end + 1):
    if number > 1:
        for divisor in range(2, number):
            if number % divisor == 0:
                break
        else:
            print(number)
            count += 1
            total += number

print("Total prime numbers:", count)
print("Sum of prime numbers:", total)
