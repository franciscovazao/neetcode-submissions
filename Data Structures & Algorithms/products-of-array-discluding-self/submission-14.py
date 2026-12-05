class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        count = 0

        for x in nums:
            if x == 0:
                count += 1
                if count > 1:
                    return [0] * len(nums)
            else:
                prod *= x

        if count == 1:
            return [prod if x == 0 else 0 for x in nums]

        return [prod // x for x in nums]
        