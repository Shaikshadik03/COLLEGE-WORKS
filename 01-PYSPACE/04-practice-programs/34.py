def factorial(a):
    count = 1
    for i in range(1,a+1):
        count *= i
        i += 1
    print(count)

factorial(9)