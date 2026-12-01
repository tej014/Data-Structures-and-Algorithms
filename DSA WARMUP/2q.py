# Temperature Converter
# Given a temperature temp and a scale scale, convert the temperature to the other scale.

# If scale is "C", then temp is in Celsius and you return the equivalent Fahrenheit value using F = temp * 9 / 5 + 32.

# If scale is "F", then temp is in Fahrenheit and you return the equivalent Celsius value using C = (temp - 32) * 5 / 9.

# Round the result to 2 decimal places.

# Example 1:
# Input: temp = 100, scale = "C"

# Output: 212.00

# Example 2:
# Input: temp = 32, scale = "F"

# Output: 0.00

class Solution:
    def convert(self ,temp: float, scale: str) -> float:
        if scale == "C":
            return round(temp * 9 / 5 + 32,2)
        elif scale == "F":
            return round((temp - 32) * 5 / 9,2)
    

obj = Solution()
print(obj.convert(232,"C"))



        

