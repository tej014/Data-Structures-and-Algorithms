# Example 1:
# Input: a = 5, b = 7

# Output: [7,5]

# Example 2:
# Input: a = -3, b = 9

# Output: [9,-3]

class Solution:
    def swap(self,a: int, b: int) -> list[int]:
        temp = a
        a = b
        b = temp
        return [a,b]
obj = Solution()
print(obj.swap(5,7))