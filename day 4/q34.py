# Write a function that returns the nth Fibonacci number using memoization (a dictionary cache). 
# Example: fib(10) -> 55

def fib(n, memo=None):
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]
    if n <= 0:
        return 0
    if n == 1:
        return 1

    memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]

print(fib(10))  
