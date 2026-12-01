# Calculate sum of all numbers from 1 to a given number, with loop function

def calculate_sum(num):
    total = 0
    for i in range(1, num + 1):
        total += i
    return total

number = int(input("Enter a number: "))
print(calculate_sum(number))