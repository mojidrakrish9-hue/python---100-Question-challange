# Print the multiplication table of a number from 1 to 10. 
# Example: Input: 4 -> 4 x 1 = 4 ... 4 x 10 = 40

a = int(input("Enter the table no: "))

for i in range(0,10):
    print(a," x ", i,"=",a * i)
