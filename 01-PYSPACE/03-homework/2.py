#taking n as input and adding those all from 1 to n elemts..

def sum(n):
    total = 0

    for i in range(1, n + 1):
        total = total + i

    print(total)


num = int(input("Enter 0ne number: "))
sum(num)