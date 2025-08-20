f = open("file.txt")
content = f.read()
count = 0
if "Twinkle" in content: 
    print("The word 'Twinkle' is present in the content.")
else:
    print("The word 'Twinkle' is not present in the content.")
f.close()