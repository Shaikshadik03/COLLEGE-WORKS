vowels = "aeiouAEIOU"
name = "programming"
count = 0
for character in name:
    if character in vowels:
        count += 1
print("Number of vowels:", count)