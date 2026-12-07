a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))
c = int(input("Enter number 3: "))
d = int(input("Enter number 4: "))
e = int(input("Enter number 5: "))

if a > b and a > c and a > d and a > e:
    print("Greatest number:", a)
elif b > c and b > d and b > e:
    print("Greatest number:", b)
elif c > d and c > e:
    print("Greatest number:", c)
elif d > e:
    print("Greatest number:", d)
else:
    print("Greatest number:", e)   
