class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        out = []
        for  i in range(0, len(nums)):
            for j in range(len(nums)-1, i, -1):
                if nums[i] + nums[j] == target:
                    out = [i,j]
        return out
