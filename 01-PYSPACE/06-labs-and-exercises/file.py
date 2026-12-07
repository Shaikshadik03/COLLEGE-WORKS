# # file = open("C:\Users\arsha\Desktop\git-practice\about manoj.txt",'r')


# # readcontent = file.read()
# # print(readcontent)



# path = r"C:\Users\arsha\Desktop\git-practice\about manoj.txt"

# # write
# file = open(path, 'w')
# file.write('programming is fun.\n')
# file.write('program for begginer \n')
# file.close()

# # read + print
# file = open(path, 'r')
# print(file.read())
# file.close()




path = r"C:\Users\arsha\Desktop\git-practice\about manoj.txt"

with open(path, 'r') as file:
    print(file.read())