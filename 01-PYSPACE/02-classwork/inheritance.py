# class Animal:
#     def eat(self):
#         print("Animal is Eating")


# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# d = Dog()
# d.eat()
# d.bark()





# class Dog:
#     def sound(self):
#         print("Dog barks")
# class Cat:
#     def sound(self):
#         print("cat meows")


# d = Dog()
# c = Cat()

# d.sound()
# c.sound()






# from abc import ABC, abstractmethod

# class Animal (ABC):

#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# d = Dog()
# d.sound()







# class Student:
#     def __init__(self):
#         print("marks :" , self.__marks)


# s = Student()
# s.Display()




# a = 40
# b = 30

# if a > b:
#     print("a is greater")








a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))
c = int(input("Enter number 3: "))
d = int(input("Enter number 4: "))
e = int(input("Enter number 5: "))

if a > b and a > c and a > d and a > e:
    print("Greatest number:", a)
elif b > c and b > d and b > e:
    print("Greatest number:", b)
elif c > d and c > e:
    print("Greatest number:", c)
elif d > e:
    print("Greatest number:", d)
else:
    print("Greatest number:", e)   