class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        res=0

        l=0

        tmplist=0
        tmpdict=defaultdict(int)
        for r in range(len(s)):
            tmpdict[s[r]]+=1
            if k<(r-l+1-max(tmpdict.values())):
                tmpdict[s[l]]-=1
                l+=1
            res=max(res,r-l+1)
        
        return res
