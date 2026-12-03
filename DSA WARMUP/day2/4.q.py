# Grade from Marks

# Given an integer marks between 0 and 100, return the corresponding letter grade.

# The grade bands are:

# 90 to 100 returns "A"
# 80 to 89 returns "B"
# 70 to 79 returns "C"
# 60 to 69 returns "D"
# below 60 returns "F"
# Example 1:
# Input: marks = 95

# Output: "A"

# Example 2:
# Input: marks = 72

# Output: "C"

class Solution:
    def grade(self, marks: int) -> str:
        if 90 <= marks <= 100:
            return "A"
        elif 80 <= marks <= 89:
            return "B"
        elif 70 <= marks <= 79:
            return "C"
        elif 60 <= marks <= 69:
            return "D"
        else:
            return "F"


print(Solution().grade(85))