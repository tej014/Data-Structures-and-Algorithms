# Print Numbers from 1 to N
# Given an integer n, return an array of the integers 
# from 1 to n in increasing order.
# The first element of the array is 1, the last element is n, 
# and every integer in between appears exactly once.
# Example 1:
# Input: n = 5
# Output: [1,2,3,4,5]
# Example 2:
# Input: n = 3
# Output: [1,2,3]

class Solution:
    def printNumbers(self, n: int) -> list[int]:
        i = 1
        result = []
        while i < n+1:
            result.append(i)
            i = i + 1
        return result

print(Solution().printNumbers(5))
print(Solution().printNumbers(3))