# Given an integer n, build an n × n square where the border is drawn with the * 
# character and the inside is left empty. Return the square as an array of n strings, 
# one per row.

# A cell holds a * when it sits on the outer frame, which means the top row, the bottom
# row, the leftmost column, or the rightmost column. Every cell strictly inside the 
# frame holds a space. Each row string therefore has a length of exactly n.

class Solution:
    def hollowSquare(self, n: int) -> list[str]:
        result = []
        for i in range(1,n+1):
            if i==1 or i==n:
                print("*"*n)
            elif True:
                print(("*"*1)+(" "*(n-2))+("*"*1))

Solution().hollowSquare(5)
