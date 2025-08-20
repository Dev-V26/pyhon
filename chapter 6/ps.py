
marks1 = int(input("Enter marks for subject 1: "))
marks2 = int(input("Enter marks for subject 2: "))
marks3 = int(input("Enter marks for subject 3: "))

#checking total_percentage
total_marks = marks1 + marks2 + marks3
total_percentage = (total_marks / 300) * 100

if( total_percentage >= 40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("You are pass.",total_percentage)
else:
    print("You are fail.", total_percentage)