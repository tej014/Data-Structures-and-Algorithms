# Given three numbers principal, rate, and time, return a two-element array [simpleInterest, compoundInterest].

# The simple interest is the interest earned on the original principal only:

# simpleInterest = principal * rate * time / 100

# The compound interest is the interest earned when each year's interest is added back to the balance, so the next year earns interest on a larger amount. With interest compounded annually:

# compoundInterest = principal * (1 + rate/100)^time - principal

# Round each value to two decimal places.

class Solution:
    def interest(self, principal: float, rate: float, time: float) -> list[float]:
        simpleInterest = principal * rate * time / 100
        compoundInterest = principal * (1 + rate/100)**time - principal
        return [round(simpleInterest,2),round(compoundInterest,2)]      # ----- > always see in which formate we have to return

obj = Solution()
print(obj.interest(1000,5,2))    