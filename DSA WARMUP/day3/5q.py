# Given a positive integer n, 
# return the sum of all of its divisors, including 1 and n itself.

# A divisor of n is any positive integer that divides n with no 
# remainder. For example, the divisors of 12 are 1, 2, 3, 4, 6, 12, and their sum is 28.

# Example 1:
# Input: n = 12

# Output: 28

# Example 2:
# Input: n = 6

# Output: 12


class Solution:
    def sumOfDivisors(self, n: int) -> int:
        i = 1
        count = 0
        while i < n+1:
            if n % i == 0:
                count = count + i
            i = i + 1
        return count
print(Solution().sumOfDivisors(12))
print(Solution().sumOfDivisors(6))
