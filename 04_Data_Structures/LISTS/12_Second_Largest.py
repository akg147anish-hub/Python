"""
Question:
Find the second largest distinct element without sorting.
"""

numbers = [10, 50, 30, 50, 40, 20]

unique_numbers = list(set(numbers))

if len(unique_numbers) < 2:
    print("Second largest element does not exist")
else:
    largest = max(unique_numbers)
    unique_numbers.remove(largest)

    second_largest = max(unique_numbers)

    print("Second largest:", second_largest)