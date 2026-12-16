class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        numset = set(nums)
        for n in range(len(nums)+1):
            if n in numset: pass
            else: return n