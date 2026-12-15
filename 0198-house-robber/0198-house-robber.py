class Solution:
    def rob(self, nums: list[int]) -> int:
        dp=[-1]*(101)
        def solve(nums,i,n):
            if i>=n:
                return 0
            if dp[i]!=-1:
                return dp[i]
            steal=nums[i]+solve(nums,i+2,n)
            skip=solve(nums,i+1,n)
            dp[i]=max(steal,skip)
            return dp[i]
        return solve(nums,0,len(nums))
        