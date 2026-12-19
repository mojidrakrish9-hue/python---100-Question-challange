#  Capitalize the first letter of each word without using .title(). 
# Example: Input: hello big world -> Hello Big World

# a = "hello big world"
# print(a.title())


text = input()
word = text.split()
result =[]
for words in word:
    result.append(words[0].upper()+words[1:].lower())

print(" ".join(result))
