# Write a recursive function that returns the factorial of n. 
# Example: Input: 5 -> 120

def factorial(n):
    if n <0 :
        return "Factorial is not exist"
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2,n+1):
            result*=i 
        return result

num = int(input("Enter the number"))
print((f"The factorial of {num} is {factorial(num)}"))