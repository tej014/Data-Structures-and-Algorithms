# Write a function areaAndPerimeter(shape, dims) 
# that returns the area and the perimeter of a 2D shape 
# as a two-element array [area, perimeter], 
# with each value rounded to two decimal places.

# The shape argument is a string naming one of four supported shapes, 
# and dims is an array of the numbers that describe it:

# "rectangle" with dims = [length, width]. 
# Area is length * width, and perimeter is 2 * (length + width).
# "square" with dims = [side]. 
# Area is side * side, and perimeter is 4 * side.
# "circle" with dims = [radius]. 
# Area is PI * radius * radius, and the perimeter is the 
# circumference 2 * PI * radius. Use PI = 3.14159.
# "triangle" with dims = [a, b, c]. Perimeter is a + b + c, and 
# area comes from Heron's formula: let s = (a + b + c) / 2, 
# then area is sqrt(s * (s - a) * (s - b) * (s - c)).

class Solution:
    def area_and_perimeter(self, shape: str, dims: list[float]) -> list[float]:
        if shape == "rectangle":
            length = dims[0]
            width = dims[1]
            Area = length * width
            perimeter = 2 * (length + width)
            return [Area,perimeter]
        elif shape == "square":
            side = dims[0]
            Area = side ** 2
            perimeter = 4 * side 
            return [Area,perimeter]
        elif shape == "circle":
            radius = dims[0]
            PI = 3.14159
            Area = PI * radius * radius
            perimeter = 2 * PI * radius
            return [Area,perimeter]
        elif shape == "triangle":
            a = dims[0]
            b = dims[1]
            c = dims[2]
            s = (a + b + c) / 2
            Area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
            perimeter = a + b + c
            return [Area, perimeter]

obj = Solution()
print(obj.area_and_perimeter(shape = "triangle", dims = [3,4,5]))
