# Given an integer n, build a left-aligned right triangle with n  
# rows where only the edges are drawn with the * character. Return the triangle 
# as an array of n strings, one per row.

# Row i, counting from 1 to n, contains i positions indexed j from 0 to i - 1.
# A position holds a * when it is the first column (j == 0), the last column of 
# that row (j == i - 1), or anywhere on the final row (i == n). Every other position 
# holds a space. The length of each row equals its row number i.



class Solution:

    def hollowTriangle(self, n: int) -> list[str]:
        result =[]
        result.append("*")
        for i in range(1,n-1):
            space=i-1
            result.append(("*")+(" "*space)+("*"))
        if n>1:
            result.append(("*"*n))
        return result

print(Solution().hollowTriangle(10))
