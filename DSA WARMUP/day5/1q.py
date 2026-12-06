# Given an integer n, return true if n is a prime number and false otherwise.

# A prime number is an integer greater than 1 that has no positive divisors other 
# than 1 and itself. Any value of 1 or less, including 0 and negative numbers, is not prime.

class Solution:
    def isPrime(self, n: int) -> bool:
        count=0
        for i in range(1,n+1):
            if n%i==0:
                count=count+1
        print(count) 
        if count == 2:
            print("Is Prime Number")
        else:
            print("Is Not Prime Number")

Solution().isPrime(11)