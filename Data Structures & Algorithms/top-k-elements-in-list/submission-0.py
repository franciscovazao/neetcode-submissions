class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        numdic = {}

        for n in nums:

            numdic[n]= numdic.get(n,0) + 1

        res = sorted(numdic, key= numdic.get, reverse=True)

        return res[:k]