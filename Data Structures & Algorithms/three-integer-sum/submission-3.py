class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        res=[]
        nums.sort()

        for i, num in enumerate(nums):
            if num>0:
                break
            if i>0 and num==nums[i-1]:
                continue
            
            l,r=i+1,len(nums)-1

            while l<r:
                lrsum=nums[l]+nums[r]

                if lrsum + num >0:
                    r-=1
                elif lrsum +num<0:
                    l+=1
                elif lrsum +num==0:
                    res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    while nums[l]==nums[l-1] and l<r:
                        l+=1

        return res




        

        
            