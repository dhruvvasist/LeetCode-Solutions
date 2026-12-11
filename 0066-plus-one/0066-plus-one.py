class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = 0
        out = []
        for i in digits:
            num = num*10 + i
        num+=1
        for i in str(num):
            out.append(int(i))
        return out
