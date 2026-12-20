# Merge two dictionaries. When a key exists in both, the second dictionary's value wins. 
# Example: a={x:1,y:2}, b={y:5,z:3} -> {x:1,y:5,z:3}
a ={"x":1,"y":2}

b = {"y":5,"z":3}

c = a | b

print(c)