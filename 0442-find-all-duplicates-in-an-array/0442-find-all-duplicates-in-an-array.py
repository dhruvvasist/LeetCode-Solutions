class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        i = 0
        while i<len(nums):
            correct_idx = nums[i] - 1
            if nums[i] != nums[correct_idx]:
                nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
            else:
                i+=1
        out = []
        for i in range(len(nums)):
            if nums[i] != i+1:
                out.append(nums[i])
        return out
                