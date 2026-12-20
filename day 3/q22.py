# Find the character that appears most often in a string. 
# Example: Input: banana -> a

text = "banana"
counts = {}

for char in text:
    if char in counts:
        counts[char] += 1
    else:
        counts[char] = 1

max_char = ""
max_count = 0

for char, count in counts.items():
    if count > max_count:
        max_count = count
        max_char = char

print(max_char)  # Output: a
