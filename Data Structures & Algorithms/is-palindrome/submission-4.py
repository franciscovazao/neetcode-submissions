class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        snew= "".join(c.lower() for c in s if c.isalnum())

        length=len(snew)
        if length%2==0:
            if snew[:length//2] == snew[length//2:][::-1]:
                return True
            else:
                return False
        
        if length%2==1:
            if snew[:int(length/2)] == snew[int(length/2)+1:][::-1]:
                return True
            else:
                return False
