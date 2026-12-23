# Write a generator function that yields every prime number below n. 
# Example: primes_below(20) yields 2 3 5 7 11 13 17 19

def primes_below(n):
    for num in range(2, n):
        if all(num % i != 0 for i in range(2, int(num ** 0.5) + 1)):
            yield num

print(*primes_below(20)) 
