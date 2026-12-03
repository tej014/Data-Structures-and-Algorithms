# Given three positive numbers a, b, and c 
# representing side lengths, d
# etermine whether they can form a valid triangle.

# Return true if the three lengths form a triangle and false otherwise.

# Example 1:
# Input: a = 3, b = 4, c = 5

# Output: true

# Example 2:
# Input: a = 1, b = 1, c = 2

# Output: false

class Solution:
    def isValidTriangle(self, a: float, b: float, c: float) -> bool:
        return a + b > c and b + c > a and c + a > b
            
        
print("# Example 1:# Input: a = 3, b = 4, c = 5","\n",Solution().isValidTriangle(3,4,5))
print("# Example 2:# Input: a = 1, b = 1, c = 2","\n",Solution().isValidTriangle(1,1,2))