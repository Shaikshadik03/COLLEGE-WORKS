""" # 1.reads a string from user and print it 
string = input("enter something: ")
print("you entered",string)


# 2.create a string"hello world to strings" and print the characters "w" using positive indexing and print the caracters "s" using negative indexing.
string1 = "hello world to strings"
print(string1[6])
print(string1[-1])


# 3.read a string from user and print it in reverse order 
string2 = input("Enter something to reverse: ")
print(string2[::-1])



# 4.check wether the given string is palidrome or not .

string3 = input("enter something to check palidrome or not: ")
rev = string3[::-1]
if string3 == rev:
    print("its a palidrome")
else:
    print("its not a palidrome")
    """


# 5.check the user input is palidrome or symmetric

name = input("enter something: ")
# rev = name[::-1]
lenth = len(name)
if lenth % 2 ==0:
    print(name[0:lenth/2],name[lenth/2:-1])























# if string3 == rev:
#     print("its a palidrome")
# else:
#     print("its not a palidrome")










