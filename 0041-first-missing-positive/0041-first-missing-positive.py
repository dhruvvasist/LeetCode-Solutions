class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            while (0 < nums[i] <= len(nums)) and (nums[i] != i+1) and (nums[i] != nums[nums[i]-1]) : 
                correct = nums[i] - 1 
                nums[i], nums[correct] = nums[correct], nums[i]
        for i in range(len(nums)):
            if nums[i] != i+1:
                return i+1
        return len(nums)+1