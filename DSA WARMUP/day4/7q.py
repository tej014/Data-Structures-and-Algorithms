# Given an integer n, build a diamond of * characters that is 2n - 1 rows tall 
# and 2n - 1 characters wide at its widest point. Return the diamond as an array 
# of strings, one per row.

# The diamond is made of two pyramids. The top half grows from a single star up to 
# 2n - 1 stars across n rows, and the bottom half mirrors the top by repeating rows 
# n - 1 down to 1. For a pyramid row k, counting from 1 to n, the line has n - k leading 
# spaces followed by 2k - 1 stars, with no trailing spaces after the last star.
n = 8

for i in range(1,n+1):
    space=n-i
    star=(2*i)-1
    print((" "*space)+("*"*star))
for j in range(n-1,0,-1):
    space = n-j
    star = (2*j)-1
    print((" "*space)+("*"*star))