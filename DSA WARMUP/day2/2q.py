# Given an integer n, classify it as positive, negative, or zero.

# Return "Positive" if n is greater than 0, "Negative" if n is less than 0, and "Zero" if n equals 0.

# Example 1:
# Input: n = 5

# Output: "Positive"

# Example 2:
# Input: n = 0

# Output: "Zero"

class Solution:
    def classify(self, n: int) -> str:
        if n > 0:
            return "Positive"
        elif n < 0:
            return "Negative"
        else:
            return "Zero"

obj = Solution()
print(obj.classify(-3))