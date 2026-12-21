# Find the second largest distinct value in a list. 
# Example: Input: [4, 9, 2, 9, 7] -> 7

value = [4,9,2,9,7]
uniqe =[]
for values in value:
    if values not in uniqe:
        uniqe.append(values)

uniqe.sort(reverse=True)
print(uniqe[1])