class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n!=1:
            if n in seen :
                return False
            seen.add(n)
            out = 0
            while n>0:
                last = n%10
                out+=last**2
                n//=10
            n = out
            
        return True