# Given an integer n, return an array of all prime numbers p with 2 <= p <= n, in increasing order.

# A prime number is a whole number greater than 1 whose only divisors are 1 and itself. 
# If there are no primes in range, return an empty array.

class Solution:
    def primesUpTo(self, n: int) -> list[int]:
        result=[]
        for i in range(2,n+1):
            x=i
            count=0
            for j in range(1,x+1):
                if x%j==0:
                    count=count+1
            if count == 2:
                result.append(x)
        return result

print(Solution().primesUpTo(20))