# Count how many times each element appears in a list and store the counts in a dictionary.
# Example: Input: [a,b,a] -> {a:2, b:1}

arr = ['a', 'b', 'a']
count = {}

for element in arr:
    if element in count:
        count[element] += 1
    else:
        count[element] = 1

print(count)