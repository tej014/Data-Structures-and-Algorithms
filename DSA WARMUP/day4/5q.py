class Solution:
    def hollowSquare(self, n: int) -> list[str]:
        result = []
        for i in range(1,n+1):
            if i==1 or i==n:
                print("*"*n)
            elif True:
                print(("*"*1)+(" "*(n-2))+("*"*1))

Solution().hollowSquare(5)
