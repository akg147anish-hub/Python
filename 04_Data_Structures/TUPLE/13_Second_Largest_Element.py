numbers = (10, 50, 30, 50, 40, 20)

unique = sorted(set(numbers))

if len(unique) >= 2:
    print("Second largest:", unique[-2])
else:
    print("Second largest element does not exist")