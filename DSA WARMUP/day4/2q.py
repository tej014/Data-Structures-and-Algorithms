# Given an integer n, build an inverted right-angled triangle made of stars and
# return it as an array of strings, where each string is one row.

# The triangle has n rows, but it starts wide and shrinks. The first row 
# holds n stars, the next row holds one fewer, and the count keeps dropping
# by one until the last row holds a single star. Row number i holds n - i + 1
# stars. Every row is left-aligned, so there are no leading spaces.

n = 4
i = 1
for i in range(n,0,-1):
     print("*"* n)
     n = n - 1
   