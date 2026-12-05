class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq=[[] for i in range(len(nums) +1)]

        numdic={}

        for n in nums:
            numdic[n]= numdic.get(n,0) + 1

        for n,c in numdic.items():
            freq[c].append(n)

        res = []
        for i in range(len(freq)-1, 0 ,-1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
        

            
