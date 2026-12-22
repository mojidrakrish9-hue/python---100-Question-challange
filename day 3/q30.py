# Check whether a string contains only digits without using isdigit().
# Example: Input: 2048 -> True, Input: 20a8 -> False

text = input().strip()
only_digits = bool(text)  
for char in text:
    if not ('0' <= char <= '9'):
        only_digits = False
        break

print(only_digits)


