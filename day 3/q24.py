# Remove all punctuation from a string and keep only letters, digits, and spaces. 
# Example: Input: Hi! How's it? -> Hi Hows it

text = "Hi! How's it?"
cleaned = ""

for char in text:
    if char.isalnum() or char == " ":
        cleaned += char

print(cleaned)