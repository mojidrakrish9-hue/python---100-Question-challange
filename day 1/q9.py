# Count how many vowels (a, e, i, o, u) a string contains, ignoring case. 
# Example: Input: Education -> 5

a = input().lower()
count = 0

for mks in a:
    if mks in "aeiou":
        count+=1
print(count)