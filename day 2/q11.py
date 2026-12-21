# Given a score from 0 to 100, print the grade: A (90+), B (80-89), C (70-79), otherwise F. 
# Example: Input: 85 -> B

score = int(input("Enter your score: "))

if 90<=score<=100  :
    print(" A ", score)
elif 80<=score<=89 :
    print(" B ",score)
elif 70<=score<=79:
    print(" c ",score)
else:
    print(" Fail ")
