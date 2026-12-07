# taking n as input and printing that table of multlipication

def table(n):
    for i in range(1, 11):
        result = n * i
        print(n, "x", i, "=", result)


num = int(input("Enter a number: "))
table(num)