# Given an integer n, build a right-angled triangle made 
# of stars and return it as an array of strings, 
# where each string is one row of the triangle.

# The triangle has n rows. The first row holds a 
# single star, the second row holds two stars, and each 
# row after that adds one more star than the row above it.
#  The last row holds n stars. Every row is left-aligned, 
# so there are no leading spaces.



n = 5
for i in range(1,n+1):
    print("*"*i)
    