# Given an integer n, return its multiplication table from n × 1 to n × 10 as an array of 10 integers.

# The first element holds n × 1, the second holds n × 2, and so on through n × 10 in the last position.

# Example 1:
# Input: n = 5

# Output: [5,10,15,20,25,30,35,40,45,50]

# Example 2:
# Input: n = 7

# Output: [7,14,21,28,35,42,49,56,63,70]

class Solution:
    def multiplicationTable(self, n: int) -> list[int]:
        result = []
        for i in range(1,10+1):
            result.append(n*i)
        return result
print(Solution().multiplicationTable(5))
print(Solution().multiplicationTable(7))