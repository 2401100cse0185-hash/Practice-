class Solution:
    def square_of_digits(self,n):
        res=0
        while n:
            res+=(n%10)*(n%10)
            n=n//10
        return res
    def isHappy(self, n: int) -> bool:
        slow=n
        fast=n
        while True:
            slow=self.square_of_digits(slow)
            fast=self.square_of_digits(fast)
            fast=self.square_of_digits(fast)
            if fast==1:
                return True
            if slow==fast:
                return False
        
        