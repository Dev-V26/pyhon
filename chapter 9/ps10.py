with open("delete_content.txt","r") as file:
    content = file.read()

if (content != ""):
    with open("delete_content.txt","w") as file:
        file.write("")
