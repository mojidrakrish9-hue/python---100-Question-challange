# Write a recursive function that returns the sum of the digits of a number. 
# Example: Input: 9875 -> 29

def sum_of_digits(n):
    n = abs(n)  
    if n == 0:
        return 0
    return (n % 10) + sum_of_digits(n // 10)

print(sum_of_digits(9875)) 