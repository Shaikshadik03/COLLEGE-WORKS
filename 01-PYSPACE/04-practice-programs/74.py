name = input("enter your name: ")
vowels = "aeiouAEIOU"
count = 0
for vovel in vowels:
    if vovel is name:
     count += 1
    print(count)