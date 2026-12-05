class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0]<nums[len(nums)-1]:
            return nums[0]
        
        l,r=0,len(nums)-1
        mid = len(nums)//2
        while True:
            if nums[l]<nums[mid] and nums[r]<nums[mid]:
                l=mid+1
                mid = l+ (r-l+1)//2
            elif nums[r]>nums[mid] and nums[l]>nums[mid]:
                r=mid
                mid = l+(r-l+1)//2
            else:
                return min(nums[l],nums[mid])
            


