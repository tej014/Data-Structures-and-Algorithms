# Vowel or Consonant
# Given a single alphabet letter ch, determine whether it is a vowel or a consonant.

# Return "Vowel" if the letter is one of a, e, i, o, or u (in either case), 
# and "Consonant" otherwise.
# Example 1:
# Input: ch = "a"
# Output: "Vowel"
# Example 2:
# Input: ch = "Q"
# Output: "Consonant"
class Solution:
    def vowelOrConsonant(self, ch: str) -> str:
        if ch.lower() in "aeiou":
            return "Vowel"
        else:
            return "Consonant"
print(Solution().vowelOrConsonant("a"))
print(Solution().vowelOrConsonant("Q"))