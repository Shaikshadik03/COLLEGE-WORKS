vowels = "aeiouAEIOU"
name = "shaik shadik"

count = sum(1 for character in name if character in vowels)
print(count)