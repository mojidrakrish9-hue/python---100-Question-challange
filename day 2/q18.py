# Rotate a list to the right by k positions. 
# Example: Input: [1,2,3,4,5], k=2 -> [4,5,1,2,3]

arr = [1,2,3,4,5]
k = 2

print(arr[-2:])
print(arr[:-2])

print(arr[-2:]+arr[:-2])