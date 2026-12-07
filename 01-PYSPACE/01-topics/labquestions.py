

''"1. Write a Python program to read two numbers from the user and find their sum and difference."''


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num_sum = num1 + num2
num_diff = num1 - num2
print(f"Sum: {num_sum}")
print(f"Difference: {num_diff}")
print("-" * 40)



'''2. Write a Python program to swap two numbers using a temporary variable.'''



a = input("Enter value for a: ")
b = input("Enter value for b: ")

a,b = b,a
print("swapped values are: ",a,b)
print("-" * 40)



'''3. Write a Python program to find the area of a circle.'''


import math
radius = float(input("Enter the radius of the circle: "))
pi = 3.14
area_circle = pi * (radius ** 2)
print("Area of the circle: ",area_circle)
print("-" * 40)

'''4. Write a Python program to find the area and perimeter of a rectangle.'''


length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))
area_rect = length * width
perimeter_rect = 2 * (length + width)
print("Area of the rectangle: ",area_rect)
print("Perimeter of the rectangle:", perimeter_rect)
print("-" * 40)

'''5. Write a Python program to read a string from the user and display the string.'''


user_string = input("Enter a string: ")
print("You entered:", user_string)
print("=" * 40)


# Unit 2

'''6. Write a Python program to find the simple interest.'''


p = float(input("Enter the Principal amount (P): "))
r = float(input("Enter the Rate of interest (R%): "))
t = float(input("Enter the Time period in years (T): "))
si = (p * r * t) / 100
print("Simple Interest: ",si)
print("-" * 40)



'''7. Write a Python program to find the square of a number.'''


num = float(input("Enter a number to find its square: "))
square = num ** 2
print(f"The square of {num} is {square}")
print("-" * 40)



'''8. Write a Python program to check whether a given number is even or odd.'''


num_check = int(input("Enter an integer: "))
if num_check % 2 == 0:
    print(f"{num_check} is Even.")
else:
    print(f"{num_check} is Odd.")
print("-" * 40)



'''9. Write a Python program to find the largest number among three numbers.'''


n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
n3 = float(input("Enter third number: "))
if (n1 >= n2) and (n1 >= n3):
    largest = n1
elif (n2 >= n1) and (n2 >= n3):
    largest = n2
else:
    largest = n3
print(f"The largest number is: {largest}")
print("-" * 40)



'''10. Write a Python program to print the factors of a given number.'''




n = int(input("Enter a number to find its factors: "))

for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")
