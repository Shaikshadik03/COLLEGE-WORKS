# Python Identity Operators (is / is not)
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print("a is b:", a is b)        # True (same object in memory)
print("a is c:", a is c)        # False (different objects)
print("a == c:", a == c)        # True (equal values)
print("a is not c:", a is not c) # True
