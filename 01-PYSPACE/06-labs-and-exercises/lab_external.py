print("Student Grade Calculator")
marks1 = int(input("Marks in Subject 1: "))
marks2 = int(input("Marks in Subject 2: "))
marks3 = int(input("Marks in Subject 3: "))
marks4 = int(input("Marks in Subject 4: "))
marks5 = int(input("Marks in Subject 5: "))

total = marks1 + marks2 + marks3 + marks4 + marks5
average = total / 5
percentage = total / 500 * 100


  
print("Total Marks Obtained: ",total)
print("Average Marks: ",average)
print("Percentage: ",percentage)

#Grades for above code 
if total > 450 :
    print("Grade A+")
elif total > 400 :
    print("Grade A")
elif total > 300 :
    print("Grade B")
else:
    print("INVALID MARKS ")


