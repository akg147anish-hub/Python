"""
Question:
Rotate a list to the right by K positions.
"""

numbers = [1, 2, 3, 4, 5]
k = 2

if numbers:
    k = k % len(numbers)

    if k != 0:
        rotated = numbers[-k:] + numbers[:-k]
    else:
        rotated = numbers[:]

    print("Rotated list:", rotated)
else:
    print("List is empty")