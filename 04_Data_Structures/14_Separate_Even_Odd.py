"""
Question:
Separate even and odd numbers into different lists.
"""

numbers = [10, 15, 20, 25, 30, 35, 40]

even_numbers = []
odd_numbers = []

for number in numbers:

    if number % 2 == 0:
        even_numbers.append(number)
    else:
        odd_numbers.append(number)

print("Even:", even_numbers)
print("Odd:", odd_numbers)