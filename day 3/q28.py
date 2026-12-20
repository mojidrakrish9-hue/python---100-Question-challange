# Build a tuple of the squares of 1 to 10 and print the index of the value 49. 
# Example: Output: 6 (index of 49 in the tuple)

squares = tuple(i*i for i in range(1, 11))
print(squares.index(49)) 