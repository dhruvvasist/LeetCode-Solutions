class Solution:
    def addDigits(self, num: int) -> int:
        new = num
        while len(str(new)) != 1:
            digits = [int(n) for n in str(new)]
            new = sum(digits)
        return new