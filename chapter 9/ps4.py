word = 'Donkey'
# this parte of code will read the file 
with open('Donkey.txt', 'r') as file:
    content = file.read()

# this part of code will replace the word with '#####'
contentNew = content.replace(word, "#####")


# this part of code will write the new content to the file
with open('Donkey.txt', 'w') as file:
    file.write(contentNew)
