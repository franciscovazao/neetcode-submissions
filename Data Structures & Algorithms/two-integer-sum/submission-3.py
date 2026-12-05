class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        seen = {}

        for j, x in enumerate(nums):
            y = target - x

            if y in seen:
                return [seen[y], j]

            if x not in seen:
                seen[x] = j

        return None