#  Check whether a string reads the same forwards and backwards (ignore case).
# Example: Input: Level -> True

a = "kalak"

if a == a[::-1]:
    print("True")
else:
    print("False")

s = "level"
if s == s[::-1]:
    print("True")
else:
    print("False")