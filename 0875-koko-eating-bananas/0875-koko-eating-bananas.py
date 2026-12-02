import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left=1
        right=max(piles)
        while(left<right):
            res=0
            mid=(left+right)//2
            for i in piles:
                res+=math.ceil(i/mid)
            if res<=h:
                right=mid
            else:
                left=mid+1
        return right
              