# Given an integer n, 
# return its absolute value without using any built-in 
# absolute value function (such as Math.abs, abs, or fabs).

# The absolute value of a number is 
# its distance from zero, so it is always non-negative. 
# For example, the absolute value of -5 is 5, 
# and the absolute value of 5 is also 5.


class Solution:
    def absolute_value(self, n: int) -> int:
        if n < 0:
            return n*-1
        else:
            return n

obj = Solution()
print(obj.absolute_value(-15))