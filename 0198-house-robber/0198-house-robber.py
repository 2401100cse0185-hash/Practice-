class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        dp=[-1]*(n+1)
        def solve(i):
            if i>=n:
                return 0
            if dp[i]!=-1:
                return dp[i]
            steal=nums[i]+solve(i+2)
            skip=solve(i+1)
            dp[i]=max(skip,steal)
            return dp[i]
        return solve(0)

        