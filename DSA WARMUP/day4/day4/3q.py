# Given an integer n, build a centered pyramid of stars and return it as an array 
# of strings, where each string is one row.

# The pyramid has n rows and a total width of 2n - 1 characters. Each row is a block 
# of stars centered over that width, padded on the left with spaces. Row number i has 
# n - i leading spaces followed by 2i - 1 stars. The top row has a single star, and 
# each row below adds two more stars while losing one space, so the stars stay centered.
#  There are no trailing spaces.


n = 4
i = 1
while i<n+1:
    space = n - i
    star = 2 * i -1
    print((" "*space)+("*"*star))
    i = i + 1