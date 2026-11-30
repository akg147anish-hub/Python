"""
Question:
Find the index of an element in a list.
"""

numbers = [10, 20, 30, 40, 50]

target = 30

if target in numbers:
    print("Index:", numbers.index(target))
else:
    print("Element not found")