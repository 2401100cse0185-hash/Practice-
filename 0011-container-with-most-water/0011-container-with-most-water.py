class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        res=0
        left=0
        right=n-1
        ans=0
        while(left<right):
            h=min(height[left],height[right])
            l=right-left
            area=h*l
            ans=max(area,ans)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return ans



        