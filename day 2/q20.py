# Print the FizzBuzz sequence from 1 to 30: Fizz for multiples of 3, Buzz for 5, FizzBuzz for both. 
# Example: Output: 1 2 Fizz 4 Buzz ...

for i in range(1,31):
    if i % 3==0 or i% 5 ==0:
        print("Fizz")
    else:
        print(i)