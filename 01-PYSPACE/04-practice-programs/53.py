vowels = "aeiouAEIOU"
name = "shaik shadik"
count = 0
for char in name:
    if char in vowels:
        count += 1
print(count)