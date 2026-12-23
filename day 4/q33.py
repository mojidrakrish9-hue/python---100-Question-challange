# Write a function greet(name, greeting='Hello'). Call it with and without the second argument. 
# Example: greet('Asha') -> Hello, Asha; greet('Asha', 'Hi') -> Hi, Asha

def greet(name, greeting='Hello'):
    return f'{greeting}, {name}'

print(greet('Asha'))  
print(greet('Asha', 'Hi')) 
