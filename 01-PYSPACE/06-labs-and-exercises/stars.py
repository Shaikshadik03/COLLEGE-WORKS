# for i in range(6):
#     print("*" * i)



n = 0
for i in range(5):
    s = ''
    for j in range(i + 1):
        s += str(n % 10)
        n += 1
    print(s)   
    



















