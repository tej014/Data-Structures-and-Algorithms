# Given an integer n, build Floyd's Triangle and return its rows. Floyd's Triangle fills consecutive integers starting at 1, one row at a time, from left to right. Row i (counting from 1) holds exactly i numbers.

# Return the triangle as a list of rows, where each row is a list of the integers placed in it.


# Example 1:
# Input: n = 3

# Output: [[1],[2,3],[4,5,6]]

# Example 2:
# Input: n = 5

# Output: [[1],[2,3],[4,5,6],[7,8,9,10],[11,12,13,14,15]]
n = 4
num = 1
i=1
while i < n+1:
    j = 1
    while j < i+1:
        print(num,end="")
        num = num + 1
        j=j+1
    print("")
    i=i+1
