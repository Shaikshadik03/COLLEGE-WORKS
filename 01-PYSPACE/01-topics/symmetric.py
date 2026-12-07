n = input("enter something: ")
lent = len(n)
hlen = lent//2
firsthalf = n[0:hlen]
secondhalf = n[hlen:lent]
if lent%2==0:
    if firsthalf == secondhalf:
        print("its a symmetric")
    else:
        print("its not symmetric")
else:
    print("odd lenth words cant define as symmetric ")



# n = input("enter something: ")
# lent = len(n)
# hlen = lent // 2
# firsthalf = n[0:hlen]

# # FIX: Remove the '-1' so it includes the last character
# secondhalf = n[hlen:lent]

# if lent % 2 == 0:
#     if firsthalf == secondhalf:
#         print("its a symmetric")
#     else:
#         print("its not symmetric")
# else:
#     print("odd length strings cannot be perfectly symmetric")

