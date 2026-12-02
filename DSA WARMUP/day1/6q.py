# Given two integers dividend and divisor, 
# return an array [quotient, remainder] 
# where quotient is the result of integer division (dividend / divisor 
# keeping only the whole part) and remainder is what is left over 
# (dividend % divisor).

# The two values always satisfy the relationship 
# dividend = divisor * quotient + remainder.
# Input: dividend = 17, divisor = 5

# Output: [3,2]

# Example 2:
# Input: dividend = 3, divisor = 8

# Output: [0,3]

class Solution:
    def divide(self, dividend: int, divisor: int) -> list[int]:
        quotient = dividend // divisor
        remainder = dividend % divisor
        return [quotient,remainder]
    
obj = Solution()
print(obj.divide(17,5))