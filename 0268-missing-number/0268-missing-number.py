class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        for n in range(len(nums)+1):
            if n in set(nums): pass
            else: return n