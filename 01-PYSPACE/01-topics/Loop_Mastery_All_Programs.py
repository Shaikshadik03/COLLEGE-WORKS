# ========================================================
# PYTHON LOOP MASTERY - ALL PRACTICE PROGRAMS (1 - 74)
# Author: Shaik Shadik
# ========================================================


# --------------------------------------------------------
# Problem #1
# --------------------------------------------------------
n = 5
for i in range(10):
    print("5 x",i,"=",5*i)

# --------------------------------------------------------
# Problem #2
# --------------------------------------------------------
for i in range(10,1,-1):
    if(i==5):
        print("   ")
    else:
        print(i)

# --------------------------------------------------------
# Problem #3
# --------------------------------------------------------
total = 0

for i in range(1,11):
    
    total += i
print(total)

# --------------------------------------------------------
# Problem #4
# --------------------------------------------------------
for i in range(1,101):
    print(i)

# --------------------------------------------------------
# Problem #5
# --------------------------------------------------------
#"""for i in range(100,0,-1):
#    print(i)"""

count = 0
while count <= 100 :
    print("hi",count)
    count += 1

# --------------------------------------------------------
# Problem #6
# --------------------------------------------------------
n = int(input("enter a number: "))
print("multlipication table of your",n,"is: ")

for i in range(10):
    print(n,"x",i,"=",n*i)

# --------------------------------------------------------
# Problem #7
# --------------------------------------------------------
i = 1
while i <= 5:
 print(i)
 i = i+1

# --------------------------------------------------------
# Problem #8
# --------------------------------------------------------
#for i in range(11):
#    print(i*i)
list = []
i = 1
while i <= 10:
    list.append(i*i)
    i += 1
print(list)

# --------------------------------------------------------
# Problem #9
# --------------------------------------------------------
x = 81
tup = (1,4,9,16,25,36,49,64,81,100)
x = 81
if x in tup:
    print(f"element {x} found in index {tup.index(x)}")
else:
    print("not found")

# --------------------------------------------------------
# Problem #10
# --------------------------------------------------------
i = 0
while i<= 5:
    print(i)
    i += 1
    if(i==3):
        break

# --------------------------------------------------------
# Problem #11
# --------------------------------------------------------
for i in range(0,31,3):
    print(i)

# --------------------------------------------------------
# Problem #12
# --------------------------------------------------------
for i in range(100,-1,-10):
    print(i)

# --------------------------------------------------------
# Problem #13
# --------------------------------------------------------
for i in range(100,-1,-10):
    print(i,end=" ")

# --------------------------------------------------------
# Problem #14
# --------------------------------------------------------
total = 0
i = 1
while i <= 100:
    total += i
    i += 1
print(total)

# --------------------------------------------------------
# Problem #15
# --------------------------------------------------------
total = 1
i = 1
while i <= 10:
    total = total*i
    i += 1
print(total)

# --------------------------------------------------------
# Problem #16
# --------------------------------------------------------
list =[]

for i in range(0,51,4):
    print(i)
    list.append(i)
print(list)
print(list.count(i))

# --------------------------------------------------------
# Problem #17
# --------------------------------------------------------
i = 0 
while i <= 10:
    if(i==3):
        i = i+1
        continue  #skip
    print(i)
    i+=1

# --------------------------------------------------------
# Problem #18
# --------------------------------------------------------
i = 0 
while i<=10:
    if(i%2==0):
        i = i+1
        continue
    print(i)
    i +=1

# --------------------------------------------------------
# Problem #19
# --------------------------------------------------------
list =[1,2,3,4,5,6,7]
for i in list:
    print(i)

# --------------------------------------------------------
# Problem #20
# --------------------------------------------------------
i = 1
while i<= 10:
    print(i*i)
    i +=1

# --------------------------------------------------------
# Problem #21
# --------------------------------------------------------
tup = (1,4,9,16,25,36,49,64,81,100)
for char in tup:
    if(char%2==0):
        print(char)

# --------------------------------------------------------
# Problem #22
# --------------------------------------------------------
count = 0

i = 1
while i <= 10:
    count+=i
    i += 1
print(count)

# --------------------------------------------------------
# Problem #23
# --------------------------------------------------------
count = 1

for i in range(11):
     i += 1
     count*=i
print(count)

# --------------------------------------------------------
# Problem #24
# --------------------------------------------------------
list = [4,3,5,7,9]
for char in list:
    if char % 2 == 0:
        print(char)


my_list = [4, 3, 5, 7, 9]

for char in my_list:
    if char % 2 == 0:
        print(char)

# --------------------------------------------------------
# Problem #25
# --------------------------------------------------------
x = input("name:")    #it sees like in alphabetical order by each element not length
y = input("initial")
answer = x > y
print(answer)

# --------------------------------------------------------
# Problem #26
# --------------------------------------------------------
scores = [44,556,7,3,77,9,33,44]
#print(max(scores))
bignum = 0
for num in scores:
    if num > bignum:
     bignum = num
print(bignum)

# --------------------------------------------------------
# Problem #27
# --------------------------------------------------------
names = ["shadik","manoj","revanth"]
names.reverse()
print(names)
for name in names:
    print(name[::-1])

# --------------------------------------------------------
# Problem #28
# --------------------------------------------------------
names = ["shadik", "manoj", "revanth"]
for i in range(len(names)-1, -1, -1):
    print(names[i])

# --------------------------------------------------------
# Problem #29
# --------------------------------------------------------
def sum(a,b):
    sum = a+b
    return sum


print(sum(9,6))

# --------------------------------------------------------
# Problem #30
# --------------------------------------------------------
# in this by def function printing average of 3 numbers !


def average(a,b,c):
    avg = a/3+b/3+c/3
    print(avg)


average(3,4,5)

# --------------------------------------------------------
# Problem #31
# --------------------------------------------------------
print("hello", end='')
print("shadik")

# --------------------------------------------------------
# Problem #32
# --------------------------------------------------------
names = ["shadik","manoj","revanth","malik"]
def namees(list):
    print(len(list))



namees(names)

# --------------------------------------------------------
# Problem #33
# --------------------------------------------------------
'''names = ["shadik","manoj","revanth","malik"]
def naames(list):
    for naaams in names:
        print(naaams)

naames(names)'''



names = ["shadik","manoj","revanth","malik"]
def naames(list):
    print(names, end="\n")

naames(names)

# --------------------------------------------------------
# Problem #34
# --------------------------------------------------------
def factorial(a):
    count = 1
    for i in range(1,a+1):
        count *= i
    print(count)

factorial(9)

# --------------------------------------------------------
# Problem #35
# --------------------------------------------------------
# money = int(input("entre money in USD$:   "))
# INR = (money*95.68)
# print("your money in inr is ; ",INR)

def converter(usd):
    inr = usd* 95.6
    print(usd,"USD=",inr,"INR")

converter(9)

# --------------------------------------------------------
# Problem #36
# --------------------------------------------------------
def find(a):
    if(a%2==0):
        print("u entered even: ", a)
    else:
        print("u entered odd: ", a)

find(2)
find(356237827)

# --------------------------------------------------------
# Problem #37
# --------------------------------------------------------
def show(n):
    if n == 99:
        return
    print(n)
    show(n + 1)

show(10)

# --------------------------------------------------------
# Problem #38
# --------------------------------------------------------
name = "arya" , "arun"
print(type(name))

# --------------------------------------------------------
# Problem #39
# --------------------------------------------------------
for i in range(30):
    if(i%2==0):
        print(i)

# --------------------------------------------------------
# Problem #40
# --------------------------------------------------------
for i in range(30):
    if(i%2!=0):
        print(i)

# --------------------------------------------------------
# Problem #41
# --------------------------------------------------------
for i in range(50):
    if(i%5==0):
        print("fizz")
    else:
        print(i)

# --------------------------------------------------------
# Problem #42
# --------------------------------------------------------
for i in range(100):
    if(i%5==0 and i%3==0):
        print("FizzBuzz")
    elif(i%3==0):
        print("Buzz")
    elif(i%5==0):
            print("Fizz")
    else:
         print(i)

# --------------------------------------------------------
# Problem #43
# --------------------------------------------------------
f = open("demo.txt","r")
data = f.read()
print(data)
print(type(data))

# --------------------------------------------------------
# Problem #44
# --------------------------------------------------------
for i in range(10000000):
    print(i, end=" ",)

# --------------------------------------------------------
# Problem #45
# --------------------------------------------------------
vowels = "aeiouAEIOU"
name = "programming"
count = 0
for character in name:
    if character in vowels:
        count += 1
print("Number of vowels:", count)

# --------------------------------------------------------
# Problem #46
# --------------------------------------------------------
num = int(input("enter a number: "))
print("your ",num,"multlipication table is: ")
for i in range(1,11):
      if(i%5==0):
        print("its multiple of 5")
      else:
        print(num,"x",i,"=",num*i)

# --------------------------------------------------------
# Problem #47
# --------------------------------------------------------
# complex data type:

list = [1,2,1+0j,"ex"]
print(list)

# --------------------------------------------------------
# Problem #48
# --------------------------------------------------------
list = ["apple","banana","orange"]


#name = input("enter your name: ")
for char in list:
    print(char)

# --------------------------------------------------------
# Problem #49
# --------------------------------------------------------
name = input("enter your name:")
print("your reverse name:",name[::-1])

# --------------------------------------------------------
# Problem #50
# --------------------------------------------------------
fruits = ["apple","banana","orange"]
print(fruits.append("mango"))
print(fruits.extend(""))
print(len(fruits))
print(fruits)

# --------------------------------------------------------
# Problem #51
# --------------------------------------------------------
vowels = "aeiouAEIOU"
name = "shaik shadik"

count = sum(1 for character in name if character in vowels)
print(count)

# --------------------------------------------------------
# Problem #52
# --------------------------------------------------------
class Car:
    color = "blue"
    brand = "mercedis"
car1 = Car()
print(car1.brand)

# --------------------------------------------------------
# Problem #53
# --------------------------------------------------------
vowels = "aeiouAEIOU"
name = "shaik shadik"
count = 0
for char in name:
    if char in vowels:
        count += 1
print(count)

# --------------------------------------------------------
# Problem #54
# --------------------------------------------------------
i = 0
while i <= 10:
   i += 1
   print(i)

# --------------------------------------------------------
# Problem #55
# --------------------------------------------------------
num = 100
while(num>=1):
    num /= 2
    print(num)

# --------------------------------------------------------
# Problem #56
# --------------------------------------------------------
name = ""
while name != "0":
    name = input("enter a number: ")

# --------------------------------------------------------
# Problem #57
# --------------------------------------------------------
# a = "shadik"
# print(a)


# bio = ["shadik",95,0.9,True]
# print(type(bio))
# print(type(bio[0]))
# print(type(bio[1]))
# print(type(bio[2]))
# print(type(bio[3]))


# a = "shadik"
# b = 95
# print(a,b)


# a = int(input("enter a number: "))
# b = int(input("enter other number: "))
# c = a+b
# print("the sum of both numbers: ",c)


for i in range(21):
    if(i%2!=0  or i%2==1):
        print(i)
        pass

# --------------------------------------------------------
# Problem #58
# --------------------------------------------------------
num = 12345
reversed_num = 0

while num > 0:
    digit = num % 10              # Get the last digit
    reversed_num = (reversed_num * 10) + digit  # Append it to the reversed number
    num = num // 10               # Remove the last digit from num

print(reversed_num)  # Output: 54321

# --------------------------------------------------------
# Problem #59
# --------------------------------------------------------
# for num in range(51):
#     prime = True
#     for i in range(num):
#         if(i%num==0):
#             prime = False
#         break
#     if prime:
#         print(num)




# for num in range(2, 51):
#     prime = True
#     for i in range(2, num):
#         if num % i == 0:
#             prime = False
           
#     if prime:
#       print(num)





# for num in range(2, 51):
#     prime = True
#     for i in range(2,num):
#         if num%i==0:
#             prime = False
#     if prime:
#         print(num)



a = [0,"o","c","d"]
b = ["e","f","g","h"]
a.append(b)
print(a)

# --------------------------------------------------------
# Problem #60
# --------------------------------------------------------
for i in range(51):
    if(i%5==0):
        print(i)

# --------------------------------------------------------
# Problem #61
# --------------------------------------------------------
# a = 10
# while a >= 1:
#     print(a)
#     a -= 1

# n = len("sk")
# while n<10:
#     print("loop runs")
#     n = n+1

# --------------------------------------------------------
# Problem #62
# --------------------------------------------------------
# def inform(name,rollnumber):
#     print("hello",name,"your roll number is",rollnumber)


# inform("shadik",95)

# def math_operations(num1,num2):
#     print("addition: ",num1 + num2)
#     print("subtraction: ",num1 - num2)
#     print("multlipication: ",num1 * num2)
#     print("division: ",num1 / num2)
#     print("floor division: ",num1 // num2)
#     print("reminder: ",num1 % num2)
#     print("power: ",num1 ** num2)

# math_operations(2,2)




def addition(num1,num2):
    return num1+num2


result = addition(2,3)

print(result)

# --------------------------------------------------------
# Problem #63
# --------------------------------------------------------
for i in range(1,21):
    
    if i%7!=0:
     print(i)
    else:
       break

# --------------------------------------------------------
# Problem #64
# --------------------------------------------------------
for i in range(21):
    if i%3!=0:
        print(i)
    else:
        continue

# --------------------------------------------------------
# Problem #65
# --------------------------------------------------------
# for i in [5, 3, 8, 9, 9, 2]:
#     if i%8==0:
#         print("found it")
#     else:
#         

numbers = [5, 3, 8, 9, 9, 2]
for index, num in enumerate(numbers):
    if num == 8:
        print("found", index)
        break

# --------------------------------------------------------
# Problem #66
# --------------------------------------------------------
# for i in range(2,16):
#     if i%2==0 and i%7==0:
#            print(i)
#     else:
#           continue


for i in range(2, 17):
    if i % 2 == 0 and i % 7 == 0:
        print(f"Found: {i}")
        break

# --------------------------------------------------------
# Problem #67
# --------------------------------------------------------
list  = [4,-2, 7, -8, 10, -1, 3]
for i in list:
    if i!=-4:
        print(i)

# --------------------------------------------------------
# Problem #68
# --------------------------------------------------------
def student_info(name,roll_no,year,section):
    print(f"hello {name} your roll number is: {roll_no}")
    print(f"your from {year}st year and your section is {section}")
   
student_info("shadik",95,1,"BETA")

# --------------------------------------------------------
# Problem #69
# --------------------------------------------------------
def print_schools(*args):
    for schools in args:
        print(schools)

print_schools("hello","hi","how")
print_schools("hello","hi","how")

# --------------------------------------------------------
# Problem #70
# --------------------------------------------------------
x = 20 
def greet():
    global x
    
    y = 10
    x = x+10
    print(x)
    print(y)


greet()

# --------------------------------------------------------
# Problem #71
# --------------------------------------------------------
names = ["madhavan","revanth","shadik"]


for names,index in enumerate(names):
    print(names,index)



    #enumerate will return the index of the element of the list

# --------------------------------------------------------
# Problem #72
# --------------------------------------------------------
names = ["madhavan","revanth","shadik","revanth"]
marks = (91,22,33)
grades = [a,b,c]

for name,mark in zip(names,marks):
    print(mark,name)






# zip function will pront 2 lists together !

# --------------------------------------------------------
# Problem #73
# --------------------------------------------------------
age = 15
assert age < 19, "age must be less than 19"
print(age)

# --------------------------------------------------------
# Problem #74
# --------------------------------------------------------
name = input("enter your name: ")
vowels = "aeiouAEIOU"
count = 0
for vovel in vowels:
    if vovel is name:
     count += 1
    print(count)
