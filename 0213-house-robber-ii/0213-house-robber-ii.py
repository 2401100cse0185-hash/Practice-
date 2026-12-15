class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        dp=[-1]*(n)
        def solve(nums,i,end):
            if i>end:
                return 0
            if dp[i]!=-1:
                return dp[i]
            steal=nums[i]+solve(nums,i+2,end)
            skip=solve(nums,i+1,end)
            dp[i]=max(steal,skip)
            return dp[i]
        dp=[-1]*n
        take_0th_house=solve(nums,0,n-2)#due to circular arrangement 0,n-1 are neighbors
        dp=[-1]*n
        take_1th_house=solve(nums,1,n-1)
        return max(take_0th_house,take_1th_house)
        