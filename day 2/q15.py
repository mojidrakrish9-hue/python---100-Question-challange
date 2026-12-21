# Find the sum of all elements in a list without using sum(). 
# Example: Input: [3, 8, 2] -> 13

numbers= [3,8,2]
sum = 0
for num in numbers:
    sum+=num
print(sum)