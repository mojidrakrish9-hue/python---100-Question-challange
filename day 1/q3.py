#  Swap the values of two variables without using a third variable. 
# Example: a=5, b=9 -> a=9, b=5

a = int(input("a = "))
b = int(input("b = "))

a,b = b,a 
print(a)
print(b)