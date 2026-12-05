class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        snew= "".join(c.lower() for c in s if c.isalnum())

        return snew == snew[::-1]
