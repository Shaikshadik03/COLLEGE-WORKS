#taking n as input and counteng the numbers what what are divisible by 3 

def counting_3_multiples(n):
    count = 0

    for i in range(1, n + 1):
        if i % 3 == 0:
            count = count + 1

    print(count)


num = int(input("Enter a number: "))
counting_3_multiples(num)