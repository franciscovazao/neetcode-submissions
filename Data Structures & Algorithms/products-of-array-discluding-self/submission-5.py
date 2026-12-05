class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        output=[]

        prod=1
        count=0

        for i in range(len(nums)):
            if nums[i]==0:
                count+=1
            else:
                prod = prod*nums[i]
        
        if count>1:
            return [0]*len(nums)
        
        elif count==1:
            for i in range(len(nums)):
                if nums[i]==0:
                    output.append(prod)
                else:
                    output.append(0)
            return output

        elif count==0:
            for i in range(len(nums)):
                output.append(prod//nums[i])
            return output
