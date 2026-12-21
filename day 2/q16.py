# Remove duplicate values from a list but keep the first occurrence order. 
# Example: Input: [1,3,1,2,3] -> [1,3,2]

values = [1,3,1,2,3]
uniqe =[]

for value in values:
    if value not in uniqe:
        uniqe.append(value)
print(uniqe)