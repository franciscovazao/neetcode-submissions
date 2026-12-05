class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setnums = set(nums)
        count = 0

        for i in setnums:
            if i - 1 not in setnums:
                tmp = 1

                while i + tmp in setnums:
                    tmp += 1

                count = max(count, tmp)

        return count
        