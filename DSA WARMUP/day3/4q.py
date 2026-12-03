# Given an integer n, return the number of digits in n.

# Count the digits of the absolute value, so the sign of a 
# negative number does not count. The number 0 has 1 digit.

# Example 1:
# Input: n = 12345

# Output: 5

# Example 2:
# Input: n = -789

# Output: 3

class Solution:
    def countDigits(self, n: int) -> int:
        if n == 0:
            return 1
        n = abs(n)
        count = 0
        while 0 < n:
            count = count + 1
            n = n // 10
        return count
print(Solution().countDigits(12345))
print(Solution().countDigits(-789))