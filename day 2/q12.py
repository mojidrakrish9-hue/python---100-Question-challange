# Print all numbers from 1 to 50 that are divisible by 3 or by 5. 
# Example: Output starts: 3 5 6 9 10 12 15 ...


for i in range(1,50):
    if i % 3 == 0 or i % 5 == 0:
        print(i)