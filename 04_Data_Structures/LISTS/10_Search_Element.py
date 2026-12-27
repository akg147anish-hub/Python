"""
Question:
Check whether an element exists in a list.
"""

numbers = [10, 20, 30, 40, 50]

target = int(input("Enter number to search: "))

if target in numbers:
    print("Element found")
else:
    print("Element not found")  