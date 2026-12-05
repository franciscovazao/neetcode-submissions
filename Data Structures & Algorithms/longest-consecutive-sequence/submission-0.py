class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        setnums=set(nums)

        strtset=set()

        for i in setnums:
            if i-1 not in setnums:
                strtset.add(i)
            
        count=0

        for i in strtset:
            tmp=0
            for k in range(len(setnums)):    
                if i+k in setnums:
                    tmp+=1
                else:
                    break
            if tmp>count:
                count=tmp
        
        return count
