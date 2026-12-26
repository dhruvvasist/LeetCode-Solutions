class Solution:
    def myPow(self, x: float, n: int) -> float:
        negative = n<0
        prod = 1.0
        # if negative:
        #     n = -1
        n = abs(n)
        while n>0:
            if n%2==1:
                prod*=x
            x*=x
            n//=2
        return 1/prod if negative else prod