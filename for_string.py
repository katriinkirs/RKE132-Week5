text = "hello"

# for letter in text:
#     print(letter)

# for i in text:
#     print(i)

length = len(text)
print(length)

for letter in range(len(text) -1, -1, -1):
    print(text[letter])