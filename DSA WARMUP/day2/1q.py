# Given an integer n, determine whether it is even or odd.

# Return the string "Even" if n is divisible by 2, and "Odd" otherwise.

# Example 1:
# Input: n = 4

# Output: "Even"

# Example 2:
# Input: n = -3

# Output: "Odd"

class Solution:
    def evenOrOdd(self, n: int) -> str:
        
        if n % 2 == 0:
            return "Even"
        else:
            return "Odd"
obj = Solution()
print(obj.evenOrOdd(-8))