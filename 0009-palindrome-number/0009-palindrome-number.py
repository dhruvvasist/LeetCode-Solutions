class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        temp = x
        rev = 0
        while temp>0:
            r = temp%10
            temp= temp//10
            rev = rev*10+r
        if rev == x:  
            return True
        else:
            return False