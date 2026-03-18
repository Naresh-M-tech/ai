import string

text = input("Enter a string: ")
result = text.translate(str.maketrans('', '', string.punctuation))

print("Without punctuations:", result)
