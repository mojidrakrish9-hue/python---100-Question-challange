# Check whether two strings are anagrams (same letters with the same counts, ignoring spaces and case).
# Example: Input: listen, silent -> True

a = "listen"
b = "silent"

dict1 = {}
dict2 = {}

for char in a:
    if char in dict1:
        dict1[char] += 1
    else:
        dict1[char] = 1

for char in b:
    if char in dict2:
        dict2[char] += 1
    else:
        dict2[char] = 1

if dict1 == dict2:
    print(True)
else:
    print(False)
    