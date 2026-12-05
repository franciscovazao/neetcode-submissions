class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res=0

        l=0

        tmpset=set()

        for r in range(len(s)):
            while s[r] in tmpset:
                tmpset.remove(s[l])
                l+=1
            tmpset.add(s[r])
            res=max(res,r-l+1)

        return res