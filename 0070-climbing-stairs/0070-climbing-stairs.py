class Solution:
    def climbStairs(self, n: int) -> int:
        dp=[-1]*(46)
        def solve(n):
            if(n<0):
                return 0
            if(n==0):
                return 1
            if(dp[n]!=-1):
                return dp[n]
            one_step=solve(n-1)
            two_step=solve(n-2)
            dp[n]=one_step+two_step
            return dp[n]
        return solve(n)
        