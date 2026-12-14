# Valid Palindrome
# Easy
# Topics
# Company Tags
# Hints
# Given a string s, return true if it is a palindrome, otherwise return false.

# A palindrome is a string that reads the same forward and backward. It is also case-insensitive and ignores all non-alphanumeric characters.

# Note: Alphanumeric characters consist of letters (A-Z, a-z) and numbers (0-9).

# Example 1:

# Input: s = "Was it a car or a cat I saw?"

# Output: true
# Explanation: After considering only alphanumerical characters we have "wasitacaroracatisaw", which is a palindrome.

# Example 2:

# Input: s = "tab a cat"

# Output: false
s = "tab a bat"

class Solution:
    def isPalindrome(self, s: str):
        l = 0
        r = len(s) - 1

        while l < r :
            while l < r and not self.alphaNumber(s[l]):
                l += 1
            while r > l and not self.alphaNumber(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l , r = l+1 , r-1
        return True




    def alphaNumber(self,c):
        return(
            ord("A") <= ord(c) <= ord("Z") or
            ord("a") <= ord(c) <= ord("z") or
            ord("0") <= ord(c) <= ("9") 
        )

sl = Solution()
print(sl.isPalindrome(s))

