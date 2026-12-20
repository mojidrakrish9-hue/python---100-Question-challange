# Invert a dictionary so its values become keys and its keys become values. 
# Example: {a:1, b:2} -> {1:a, 2:b}

original = {'a': 1, 'b': 2}
inverted = {v: k for k, v in original.items()}
print(inverted)