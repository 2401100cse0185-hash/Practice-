class Solution:
    def fib(self, n: int) -> int:
        if n<=1:
            return n
        a=0
        b=1
        for i in range(1,n):
            c=a+b
            a=b
            b=c
        return c