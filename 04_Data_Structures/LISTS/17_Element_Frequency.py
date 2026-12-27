"""
Question:
Count the frequency of each element without using count().
"""

numbers = [10, 20, 10, 30, 20, 10, 40]

frequency = {}

for number in numbers:

    if number in frequency:
        frequency[number] += 1
    else:
        frequency[number] = 1

print("Frequency:", frequency)