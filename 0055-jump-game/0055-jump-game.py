class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n=len(nums)
        max_reach=0
        for i in range(n):
            if i>max_reach:
                return False
            else:
                max_reach=max(i+nums[i],max_reach)
                if max_reach>=n:
                    return True
        return True