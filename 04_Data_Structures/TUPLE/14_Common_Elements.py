t1 = (10, 20, 30, 40, 50)
t2 = (30, 40, 50, 60, 70)

common = tuple(x for x in t1 if x in t2)

print("Common elements:", tuple(dict.fromkeys(common)))