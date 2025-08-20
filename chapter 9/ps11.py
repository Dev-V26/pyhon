# change name of file : name.txt into python.txt

with open('name.txt', 'r') as file:
    content = file.read()

with open('rename_to_python.txt', 'w') as file:
    file.write(content)