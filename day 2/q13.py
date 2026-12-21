# Given three numbers, print the largest one without using max().
# Example: Input: 4 19 7 -> 19

a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))

if b<a and c<a:
    print("maximum no is ",a)
elif a<b and c<b:
    print("Maximum no is ",b)
else:
    print("Maximum no is ",c)