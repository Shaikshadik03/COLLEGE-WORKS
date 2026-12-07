x = 20 
def greet():
    global x
    
    y = 10
    x = x+10
    print(x)
    print(y)


greet()
