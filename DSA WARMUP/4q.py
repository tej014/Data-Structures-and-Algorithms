# Given a non-negative integer totalSeconds, 
# convert it into hours, minutes, and seconds.

# Return the result as an array [hours, minutes, seconds], 
# where hours is the number of whole hours, 
# minutes is the number of whole minutes left over after the hours, 
# and seconds is the number of seconds left over after the minutes.

class Solution:
    def seconds_to_hms(self, totalSeconds: int) -> list[int]:
        hours = totalSeconds // 3600        #----> always take 1 hr == how numch secons is 3600
        remainingSeconds = totalSeconds % 3600   #----> always take 1 hr == how numch secons is 3600
        minutes = remainingSeconds // 60        #----> always take 1 m == how numch secons is 60
        seconds = remainingSeconds % 60         #----> always take 1 m == how numch secons is 60
        return [hours, minutes, seconds]

obj = Solution()
print(obj.seconds_to_hms(76564))