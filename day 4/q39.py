# Write a decorator that prints how long the decorated function took to run. 
# Example: Wrapped function prints 'took 0.0012 s'

import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"took {elapsed:.4f} s")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

output = slow_sum(100_000) 
