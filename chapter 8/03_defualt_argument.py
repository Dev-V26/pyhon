def greet_user(name , ending = "your wellcome"):  # function initialization

    """
    hear function name is greet_user
    This function greets the user with their name.
    """
    name = input("Enter your name: ")
    print(f"hello good morning {name}")
    print(ending) #ending is a default argument

greet_user("User")  # function call with a placeholder name