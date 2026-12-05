class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        sdic={}
        tdic={}

        
        for c in s:
            sdic[c] = sdic.get(c, 0) + 1

        for c in t:
            tdic[c] = tdic.get(c, 0) + 1

        if sdic == tdic:
            return True
        else:
            return False