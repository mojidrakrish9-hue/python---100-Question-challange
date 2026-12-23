# Write a function that accepts any number of arguments and returns their average. 
# Example: avg(2, 4, 9) -> 5.0

def avg(*args):
    if not args:
        return 0
    return sum(args) / len(args)

print(avg(2, 4, 9)) 
