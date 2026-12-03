"""
Question:
Remove duplicates while preserving the original order.
"""

numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = []

for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("Unique list:", unique_numbers)