# 🐍 Python Loop Mastery - Complete Practice Notes

**Author:** Shaik Shadik  
**Total Exercises:** 74 Problems  

---

### Exercise #1

```python
n = 5
for i in range(10):
    print("5 x",i,"=",5*i)
```

---

### Exercise #2

```python
for i in range(10,1,-1):
    if(i==5):
        print("   ")
    else:
        print(i)
```

---

### Exercise #3

```python
total = 0

for i in range(1,11):
    
    total += i
print(total)
```

---

### Exercise #4

```python
for i in range(1,101):
    print(i)
```

---

### Exercise #5

```python
#"""for i in range(100,0,-1):
#    print(i)"""

count = 0
while count <= 100 :
    print("hi",count)
    count += 1
```

---

### Exercise #6

```python
n = int(input("enter a number: "))
print("multlipication table of your",n,"is: ")

for i in range(10):
    print(n,"x",i,"=",n*i)
```

---

### Exercise #7

```python
i = 1
while i <= 5:
 print(i)
 i = i+1
```

---

### Exercise #8

```python
#for i in range(11):
#    print(i*i)
list = []
i = 1
while i <= 10:
    list.append(i*i)
    i += 1
print(list)
```

---

### Exercise #9

```python
x = 81
tup = (1,4,9,16,25,36,49,64,81,100)
x = 81
if x in tup:
    print(f"element {x} found in index {tup.index(x)}")
else:
    print("not found")
```

---

### Exercise #10

```python
i = 0
while i<= 5:
    print(i)
    i += 1
    if(i==3):
        break
```

---

### Exercise #11

```python
for i in range(0,31,3):
    print(i)
```

---

### Exercise #12

```python
for i in range(100,-1,-10):
    print(i)
```

---

### Exercise #13

```python
for i in range(100,-1,-10):
    print(i,end=" ")
```

---

### Exercise #14

```python
total = 0
i = 1
while i <= 100:
    total += i
    i += 1
print(total)
```

---

### Exercise #15

```python
total = 1
i = 1
while i <= 10:
    total = total*i
    i += 1
print(total)
```

---

### Exercise #16

```python
list =[]

for i in range(0,51,4):
    print(i)
    list.append(i)
print(list)
print(list.count(i))
```

---

### Exercise #17

```python
i = 0 
while i <= 10:
    if(i==3):
        i = i+1
        continue  #skip
    print(i)
    i+=1
```

---

### Exercise #18

```python
i = 0 
while i<=10:
    if(i%2==0):
        i = i+1
        continue
    print(i)
    i +=1
```

---

### Exercise #19

```python
list =[1,2,3,4,5,6,7]
for i in list:
    print(i)
```

---

### Exercise #20

```python
i = 1
while i<= 10:
    print(i*i)
    i +=1
```

---

### Exercise #21

```python
tup = (1,4,9,16,25,36,49,64,81,100)
for char in tup:
    if(char%2==0):
        print(char)
```

---

### Exercise #22

```python
count = 0

i = 1
while i <= 10:
    count+=i
    i += 1
print(count)
```

---

### Exercise #23

```python
count = 1

for i in range(11):
     i += 1
     count*=i
print(count)
```

---

### Exercise #24

```python
list = [4,3,5,7,9]
for char in list:
    if char % 2 == 0:
        print(char)


my_list = [4, 3, 5, 7, 9]

for char in my_list:
    if char % 2 == 0:
        print(char)
```

---

### Exercise #25

```python
x = input("name:")    #it sees like in alphabetical order by each element not length
y = input("initial")
answer = x > y
print(answer)
```

---

### Exercise #26

```python
scores = [44,556,7,3,77,9,33,44]
#print(max(scores))
bignum = 0
for num in scores:
    if num > bignum:
     bignum = num
print(bignum)
```

---

### Exercise #27

```python
names = ["shadik","manoj","revanth"]
names.reverse()
print(names)
for name in names:
    print(name[::-1])
```

---

### Exercise #28

```python
names = ["shadik", "manoj", "revanth"]
for i in range(len(names)-1, -1, -1):
    print(names[i])
```

---

### Exercise #29

```python
def sum(a,b):
    sum = a+b
    return sum


print(sum(9,6))
```

---

### Exercise #30

```python
# in this by def function printing average of 3 numbers !


def average(a,b,c):
    avg = a/3+b/3+c/3
    print(avg)


average(3,4,5)
```

---

### Exercise #31

```python
print("hello", end='')
print("shadik")
```

---

### Exercise #32

```python
names = ["shadik","manoj","revanth","malik"]
def namees(list):
    print(len(list))



namees(names)
```

---

### Exercise #33

```python
'''names = ["shadik","manoj","revanth","malik"]
def naames(list):
    for naaams in names:
        print(naaams)

naames(names)'''



names = ["shadik","manoj","revanth","malik"]
def naames(list):
    print(names, end="\n")

naames(names)
```

---

### Exercise #34

```python
def factorial(a):
    count = 1
    for i in range(1,a+1):
        count *= i
    print(count)

factorial(9)
```

---

### Exercise #35

```python
# money = int(input("entre money in USD$:   "))
# INR = (money*95.68)
# print("your money in inr is ; ",INR)

def converter(usd):
    inr = usd* 95.6
    print(usd,"USD=",inr,"INR")

converter(9)
```

---

### Exercise #36

```python
def find(a):
    if(a%2==0):
        print("u entered even: ", a)
    else:
        print("u entered odd: ", a)

find(2)
find(356237827)
```

---

### Exercise #37

```python
def show(n):
    if n == 99:
        return
    print(n)
    show(n + 1)

show(10)
```

---

### Exercise #38

```python
name = "arya" , "arun"
print(type(name))
```

---

### Exercise #39

```python
for i in range(30):
    if(i%2==0):
        print(i)
```

---

### Exercise #40

```python
for i in range(30):
    if(i%2!=0):
        print(i)
```

---

### Exercise #41

```python
for i in range(50):
    if(i%5==0):
        print("fizz")
    else:
        print(i)
```

---

### Exercise #42

```python
for i in range(100):
    if(i%5==0 and i%3==0):
        print("FizzBuzz")
    elif(i%3==0):
        print("Buzz")
    elif(i%5==0):
            print("Fizz")
    else:
         print(i)
```

---

### Exercise #43

```python
f = open("demo.txt","r")
data = f.read()
print(data)
print(type(data))
```

---

### Exercise #44

```python
for i in range(10000000):
    print(i, end=" ",)
```

---

### Exercise #45

```python
vowels = "aeiouAEIOU"
name = "programming"
count = 0
for character in name:
    if character in vowels:
        count += 1
print("Number of vowels:", count)
```

---

### Exercise #46

```python
num = int(input("enter a number: "))
print("your ",num,"multlipication table is: ")
for i in range(1,11):
      if(i%5==0):
        print("its multiple of 5")
      else:
        print(num,"x",i,"=",num*i)
```

---

### Exercise #47

```python
# complex data type:

list = [1,2,1+0j,"ex"]
print(list)
```

---

### Exercise #48

```python
list = ["apple","banana","orange"]


#name = input("enter your name: ")
for char in list:
    print(char)
```

---

### Exercise #49

```python
name = input("enter your name:")
print("your reverse name:",name[::-1])
```

---

### Exercise #50

```python
fruits = ["apple","banana","orange"]
print(fruits.append("mango"))
print(fruits.extend(""))
print(len(fruits))
print(fruits)
```

---

### Exercise #51

```python
vowels = "aeiouAEIOU"
name = "shaik shadik"

count = sum(1 for character in name if character in vowels)
print(count)
```

---

### Exercise #52

```python
class Car:
    color = "blue"
    brand = "mercedis"
car1 = Car()
print(car1.brand)
```

---

### Exercise #53

```python
vowels = "aeiouAEIOU"
name = "shaik shadik"
count = 0
for char in name:
    if char in vowels:
        count += 1
print(count)
```

---

### Exercise #54

```python
i = 0
while i <= 10:
   i += 1
   print(i)
```

---

### Exercise #55

```python
num = 100
while(num>=1):
    num /= 2
    print(num)
```

---

### Exercise #56

```python
name = ""
while name != "0":
    name = input("enter a number: ")
```

---

### Exercise #57

```python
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
```

---

### Exercise #58

```python
num = 12345
reversed_num = 0

while num > 0:
    digit = num % 10              # Get the last digit
    reversed_num = (reversed_num * 10) + digit  # Append it to the reversed number
    num = num // 10               # Remove the last digit from num

print(reversed_num)  # Output: 54321
```

---

### Exercise #59

```python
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
```

---

### Exercise #60

```python
for i in range(51):
    if(i%5==0):
        print(i)
```

---

### Exercise #61

```python
# a = 10
# while a >= 1:
#     print(a)
#     a -= 1

# n = len("sk")
# while n<10:
#     print("loop runs")
#     n = n+1
```

---

### Exercise #62

```python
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
```

---

### Exercise #63

```python
for i in range(1,21):
    
    if i%7!=0:
     print(i)
    else:
       break
```

---

### Exercise #64

```python
for i in range(21):
    if i%3!=0:
        print(i)
    else:
        continue
```

---

### Exercise #65

```python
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
```

---

### Exercise #66

```python
# for i in range(2,16):
#     if i%2==0 and i%7==0:
#            print(i)
#     else:
#           continue


for i in range(2, 17):
    if i % 2 == 0 and i % 7 == 0:
        print(f"Found: {i}")
        break
```

---

### Exercise #67

```python
list  = [4,-2, 7, -8, 10, -1, 3]
for i in list:
    if i!=-4:
        print(i)
```

---

### Exercise #68

```python
def student_info(name,roll_no,year,section):
    print(f"hello {name} your roll number is: {roll_no}")
    print(f"your from {year}st year and your section is {section}")
   
student_info("shadik",95,1,"BETA")
```

---

### Exercise #69

```python
def print_schools(*args):
    for schools in args:
        print(schools)

print_schools("hello","hi","how")
print_schools("hello","hi","how")
```

---

### Exercise #70

```python
x = 20 
def greet():
    global x
    
    y = 10
    x = x+10
    print(x)
    print(y)


greet()
```

---

### Exercise #71

```python
names = ["madhavan","revanth","shadik"]


for names,index in enumerate(names):
    print(names,index)



    #enumerate will return the index of the element of the list
```

---

### Exercise #72

```python
names = ["madhavan","revanth","shadik","revanth"]
marks = (91,22,33)
grades = [a,b,c]

for name,mark in zip(names,marks):
    print(mark,name)






# zip function will pront 2 lists together !
```

---

### Exercise #73

```python
age = 15
assert(age<19, "age must be grater than" )
print(age)
```

---

### Exercise #74

```python
name = input("enter your name: ")
vowels = "aeiouAEIOU"
count = 0
for vovel in vowels:
    if vovel is name:
     count += 1
    print(count)
```

---

