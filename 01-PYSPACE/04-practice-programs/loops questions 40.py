
'''1. Print numbers from 1 to 20.'''
# for i in range(20):
#     print(i)
'''2. Print numbers from 20 down to 1.'''
# for i in range(20,0,-1):
#     print(i)
'''3. Print all even numbers between 1 and 50.'''
# for i in range(51):
#     if i%2==0:
#         print(i)
'''4. Print all odd numbers between 1 and 50.'''

# for i in range(51):
#     if i%2!=0:
#         print(i)

'''5. Print numbers from 1 to 100, skipping multiples of 5.'''

# for i in range(101):
#     if i%5==0:
#         continue
#     print(i)

'''6. Sum all numbers from 1 to N (take N as input)'''

# n = int(input("enter a number"))
# count = 0
# for i in range(1,n+1):
#     count += i
# print(count)

'''7. Count how many numbers between 1 and 100 are divisible by 7.'''
# count = 0
# for i in range(1,101):
#     if i%7==0:
#         count += 1
# print(count)

'''8. Find the average of a list of numbers using a loop (no sum()).'''

# list = [90,20,30,40,70]
# total = 0
# for num in list:
#     total += num


# average = total / len(list)

# print(average)

'''9. Calculate the factorial of a number using a loop.'''

# num = int(input("enter a number: "))
# total = 1
# for i in range(1,num+1):
#     total *= i
# print("Factorial of ",num,"is","'",total,"'")


'''10. Sum only the even numbers in a list.'''

# list = [ 5,10,15,20]
# count = 0
# for num in list:
#     if num%2==0:
#         count += num
# print(count)

'''11. Print each character of a string on a new line. '''

# name = "shadik"
# for i in name:
#     print(i)


'''12. Count the number of vowels in a string'''


# name = "shadik"
# vowel = "aeiouAEIOU"
# count = 0

# for nam in name:
#     if nam in vowel:
#         count += 1
# print(count)



'''13. Reverse a string using a loop (no slicing).'''

# name = "shadik"
# rname = ""
# for char in name:
#     rname = char + rname
# print(rname)

"""print(name[::-1])"""



'''14. Check if a string is a palindrome using a loop.'''

# name = input("enter a name: ")
# reversed_name = name[::-1]
# if(name==reversed_name):
#     print("its palidrome")
# else:
#     print("not a palidrome")


'''15. Count how many times a specific character appears in a string.'''

# name = "shaadik"
# letter = input("type one letter: ")
# count = 0
# for nam in name:
#     if nam == letter:
#         count += 1
# print("the count of letter ",letter,"is",count,"in the string name called",name)



'''16. Find the maximum value in a list without using max().'''


# list1 = [1,2,3,4,5,9,7,8,6]
# list1.sort()
# print(list1)
# print(list1[-1])
# 'print(max(list1))'

# or


# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# biggest = numbers[0]   # assume first one is biggest, start at 1

# for num in numbers:
#     if num > biggest:
#         biggest = num   # found a bigger one, update

# print(biggest)  # 8


'''17. Find the minimum value in a list without using min()'''

# list1 = [10,2,3,4,5,9,7,8,6]
# list1.sort()
# print(list1)
# print(list1[0])


'''18. Print all elements of a list in reverse order using a loop.'''

# my_list = ["apple", "banana", "cherry"]
# reversed= my_list[::-1]
# print(reversed)


'''19. Count how many elements in a list are greater than a given number.'''

# list1 = [ 1,2,3,44,55,66,77,8,9,100,200]
# count = 0
# for list in list1:
#     if list>=50:
#         count += 1
# print(count)


'''20. Create a new list containing only the positive numbers from another list.'''

# list1 = [-10,-9,-8,-7,0,1,2,3,4,5,6,7,10]
# negitive_list = []
# for list in list1:
#     if list<0:
#         negitive_list.append(list)
# print(negitive_list)

'''21. Print a multiplication table (1 to 10) using nested loops'''

# num = int(input("enter a number: "))
# for i in range(1,11):
#     print(num,"x",i,"=",num*i)




'''22. Print a right-angled triangle pattern of stars (rows 1 to 5).'''

# for i in range(1, 6):
#     print("*" * i)

'''23. Print a pyramid pattern of stars.'''


# # rows = 5

# # for i in range(1, rows + 1):
# #     # Print spaces, then print the stars
# #     print(" " * (rows - i) + "*" * (2 * i - 1))

# rows = 5

# for i in range(1, rows + 1):
#     # 1. Print the leading spaces to center the stars
#     spaces = " " * (rows - i)
    
#     # 2. Print the odd number of stars for each row (1, 3, 5, 7, 9)
#     stars = "*" * (2 * i - 1)
    
#     print(spaces + stars)



'''24. Print all pairs (i, j) where i is from 1-3 and j is from 1-3'''


# for i in range(1,4):
#     for j in range(1,4):
#         print(f"[{i},{j}]")

'''25. Find all prime numbers between 1 and 50 using nested loops.'''


# for num in range(2,51):
#     Prime = True

#     for i in range(2,num):
#         if num%i==0:
#             Prime = False
#             break
#     if Prime:
#         print(num,end=" ")


'''26. Loop through numbers 1-20, stop (break) as soon as you hit a multiple of 13.'''

# for i in range(1,20):
#     if i%13==0:
#         break
#     print(i)


'''27. Loop through a list and skip (continue) any negative numbers while summing the rest.
'''

# list1 = [-1,2,3,-5]
# list2 = []
# for list in list1:
#     if list>=1:
#         list2.append(list)
# sum1 = sum(list2)
# print(sum1)


'''28. Search for a target number in a list using a loop with break; print "not found" using a for-else if it
isn't there.'''


# list1 = [1,2,3,4,5,6,7,8,9,10]
# for index,list in enumerate(list1):
#     if list==2:
#         print("found",list,"at index",index)
#     else:
#         print("not found")


'''29. Print numbers 1-30, but stop entirely if you reach a number divisible by both 3 and 5.'''


# for i in range(1,31):
#     if i%3==0 and i%5==0:
#         break
#     print(i)


'''30. Loop through a string and break as soon as you find the first vowel; print its position.'''


# name = "shadik"
# vowels = "aeiouAEIOU"

# # Use enumerate to track both the index (position) and the character
# for index, char in enumerate(name):
#     if char in vowels:
#         print(f"First vowel '{char}' found at index position: {index}")
#         break


'''31. Keep asking the user for input until they type "exit"'''

# while True:
#     user_input = input("enter something and to exit type 'exit'; ")
#     if user_input.strip().lower() == "exit":
#         print("Good Bye !")
#         break
#     print(f"you entered: {user_input}")



'''32. Write a number-guessing loop: keep looping until the guess matches a fixed target number.
'''

# while True:
#     user_input = int(input("enter something and to exit type 'exit'; "))
#     if user_input == 55:
#         print("Good Bye ! its correct")
#         break
#     elif   user_input>55:
#         print("high")
#     elif user_input<55:
#         print("low")



'''33. Use a while loop to print the Fibonacci sequence up to 10 terms.'''
    

# term1 = 0
# term2 = 1
# count = 0
# while count<=10:
#     print(term1 ,end=" ")

#     next_term = term1 + term2


#     term1 = term2
#     term2 = next_term

#     count += 1



'''34. Use a while loop to reverse the digits of a number (e.g., 1234 -> 4321).'''


# # # num = str(input("enter a number: "))
# # # print("This is reverse of your number: ",num[::-1])


# num = int(input("enter a number: "))
# original_num = num
# reversed_num = 0

# while num > 0:
#     digit = num % 10
#     reversed_num = reversed_num * 10 + digit
#     num //= 10

# print("This is reverse of your number:", reversed_num)



'''35. Use a while loop to check whether a number is a perfect number (sum of divisors equals the
number).
'''


# # Loop through all numbers from 1 up to 100
# for num in range(1, 100000000000):
#     divisor_sum = 0
#     i = 1
    
#     # Use a while loop to find all proper divisors of the current 'num'
#     while i < num:
#         if num % i == 0:
#             divisor_sum += i
#         i += 1
        
#     # If the sum of divisors equals the number, it's a perfect number
#     if divisor_sum == num:
#         print(f"{num} is a perfect number")




'''36. Print all Armstrong numbers between 1 and 1000.'''


# Print all Armstrong numbers between 1 and 1000

for num in range(1, 1001):
    # Convert to string to easily get digits and count them
    num_str = str(num)
    power = len(num_str)
    
    # Calculate the sum of digits raised to the power
    total_sum = sum(int(digit) ** power for digit in num_str)
    
    # If the sum equals the original number, it's an Armstrong number
    if total_sum == num:
        print(num)



'''37. Given a list of numbers, find the second-largest value using only loops.'''


numbers = [12, 45, 2, 45, 32, 50, 7, 50, 48]

# Initialize variables with negative infinity to handle negative inputs
largest = float('-inf')
second_largest = float('-inf')

for num in numbers:
    if num > largest:
        # The old largest becomes the second largest
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        # Update second largest if num is between largest and second largest
        second_largest = num

print(f"The second largest value is: {second_largest}")



'''38. Count the frequency of each character in a string and store it in a dictionary, built using a loop.'''


text = "hello world"
frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("Character frequencies:")
print(frequency)


'''39. Simulate a simple ATM: loop until the user chooses to exit, allowing deposit/withdraw/check
balance each time.'''


balance = 1000.0  # Initial starting balance

while True:
    print("\n=== ATM MENU ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ")
    
    if choice == '1':
        print(f"Your current balance is: ${balance:.2f}")
        
    elif choice == '2':
        amount = float(input("Enter deposit amount: $"))
        if amount > 0:
            balance += amount
            print(f"${amount:.2f} deposited successfully.")
        else:
            print("Invalid amount. Please deposit a positive value.")
            
    elif choice == '3':
        amount = float(input("Enter withdrawal amount: $"))
        if amount > balance:
            print("Insufficient funds!")
        elif amount <= 0:
            print("Invalid amount. Please withdraw a positive value.")
        else:
            balance -= amount
            print(f"${amount:.2f} withdrawn successfully.")
            
    elif choice == '4':
        print("Thank you for using the ATM. Goodbye!")
        break  # Exits the loop
        
    else:
        print("Invalid choice. Please pick an option between 1 and 4.")




'''40. Print a diamond pattern of stars using nested loops.'''



n = 5  # Controls the size of the diamond (rows in the top half)

# 1. Top half of the diamond (including center row)
for i in range(1, n + 1):
    # Print leading spaces
    for j in range(n - i):
        print(" ", end="")
    # Print stars
    for k in range(2 * i - 1):
        print("*", end="")
    print()  # Move to next line

# 2. Bottom half of the diamond
for i in range(n - 1, 0, -1):
    # Print leading spaces
    for j in range(n - i):
        print(" ", end="")
    # Print stars
    for k in range(2 * i - 1):
        print("*", end="")
    print()  # Move to next line
