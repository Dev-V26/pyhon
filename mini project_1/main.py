'''
1 for snake
-1 for water
0 for gun
'''
import random

computer_choice = random.choice([-1, 0, 1])
User_choice = input("Enter your choice (1 for snake, -1 for water, 0 for gun): ")

# Convert input to integer
try:
    User_choice = int(User_choice)
except ValueError:
    print("Invalid input! Please enter 1, -1, or 0.")
    exit()

user_dict = {
    1: "snake",
    -1: "water",
    0: "gun"
}

# Check if user input is valid
if User_choice not in user_dict:
    print("Invalid choice! Please enter 1, -1, or 0.")
    exit()

User_number = User_choice  # Already in correct number form

print("You chose:", user_dict[User_choice])
print("Computer chose:", user_dict[computer_choice])

if computer_choice == User_number:
    print("It's a tie")

else:
    if (computer_choice == -1 and User_number == 1):
        print("You win")
    elif (computer_choice == -1 and User_number == 0):
        print("You lose")
    elif (computer_choice == 1 and User_number == -1):
        print("You lose")
    elif (computer_choice == 1 and User_number == 0):
        print("You win")
    elif (computer_choice == 0 and User_number == -1):
        print("You win")
    elif (computer_choice == 0 and User_number == 1):
        print("You lose")
    else:
        print("Something went wrong")
print("Game over")