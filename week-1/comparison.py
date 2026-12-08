a = 10
b = 20

print(a == b)  # False: equality
print(a != b)  # True: inequality
print(a < b)   # True: less than
print(a <= b)  # True: less than or equal
print(a > b)   # False: greater than
print(a >= b)  # False: greater than or equal

print((a < b) and (a != b))  # True
print((a > b) or (a != b))   # True
print(not (a == b))           # True