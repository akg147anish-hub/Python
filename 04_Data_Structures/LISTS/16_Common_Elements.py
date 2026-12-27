"""
Question:
Find common elements in three lists without using sets.
"""

list1 = [10, 20, 30, 40]
list2 = [20, 30, 50, 60]
list3 = [20, 30, 70, 80]

common = []

for number in list1:

    if number in list2 and number in list3:
        if number not in common:
            common.append(number)

print("Common elements:", common)