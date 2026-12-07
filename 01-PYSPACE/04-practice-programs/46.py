num = int(input("enter a number: "))
print("your ",num,"multlipication table is: ")
for i in range(1,11):
      if(i%5==0):
        print("its multiple of 5")
      else:
        print(num,"x",i,"=",num*i)
    