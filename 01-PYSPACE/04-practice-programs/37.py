def show(n):
    if n == 99:
        return
    print(n)
    show(n + 1)

show(10)
