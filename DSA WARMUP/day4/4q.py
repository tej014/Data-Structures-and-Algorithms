# Given an integer n, build an inverted pyramid of stars and return it as an array of 
# strings, where each string is one row.

# The inverted pyramid has n rows and a total width of 2n - 1 characters. It is the 
# centered pyramid flipped upside down, so the widest row sits at the top and the single 
# star ends up at the bottom. Row number i has i - 1 leading spaces followed 
# by 2(n - i) + 1 stars. As you move down, each row loses two stars and gains one 
# leading space, which keeps the stars centered. There are no trailing spaces.


n = 5
for i in range(1,n+1):
    space = i-1
    star = (2*n)-1
    print((" "*space)+("*"*star))
    n=n-1