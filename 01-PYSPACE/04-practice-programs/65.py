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