class Solution:
    # def dividebytwo(self, x:int) -> int:
    #     x = x/2
    #     if x == 1:
    #         return 1
    #     return self.dividebytwo(x)
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False
        return n&(n-1)==0
        # if n == 1:
        #     return True
        # if n%2==0 and self.dividebytwo(n) == 1:
        #     return True
        # return False
        # if n == 1:
        #     return True
        # if n/(n//2) == 2 and n%2 == 0 and n%3!=0 and n%5!=0 and n%7!=0:
        #     return True
        # return False
        # if n == 1: 
        #     return True
        # if n<=0 or n%2 != 0:
        #     return False
        # return self.isPowerOfTwo(n//2) 
