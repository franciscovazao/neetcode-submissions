class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        res =""

        refdic={}
        for c in t:
            refdic[c]=refdic.get(c,0)+1
        
        length=float("inf")
        l=0
        satisfied=0
        tmpdic=defaultdict(int)
        for r in range(len(s)):
            if s[r] in refdic.keys():
                tmpdic[s[r]]+=1
                if tmpdic[s[r]] == refdic[s[r]]:
                    satisfied += 1
            while satisfied==len(refdic):
                if r-l+1<length:
                    length = r-l+1
                    res=s[l:r+1]
                if s[l] in refdic.keys():
                    tmpdic[s[l]]-=1
                    if tmpdic[s[l]] < refdic[s[l]]:
                        satisfied -= 1
                l+=1

        
        return res