with open("file.txt","r") as file :
    content = file.read()

if "python" in content:
    print ("python is present in the file.")
else:
    print ("python is not present in the file.")


