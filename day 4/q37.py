# Write a function that takes **kwargs and prints each key and its value on its own line.
# Example: f(a=1, b='x') prints a 1 and b x

def f(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

f(a=1, b='x')
