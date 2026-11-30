class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res=[]
        nums.sort()
        for fixed in range(len(nums)-2):
            if fixed>0 and nums[fixed]==nums[fixed-1]:
                continue 
            left,right=fixed+1,len(nums)-1
            while left<right:
                currentTotal=nums[fixed]+nums[left]+nums[right]
                if currentTotal==0:
                    res.append([nums[fixed],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
                    while left<right and nums[right]==nums[right+1]:
                        right-=1
                elif currentTotal<0:
                    left+=1
                else:
                    right-=1
        return res          